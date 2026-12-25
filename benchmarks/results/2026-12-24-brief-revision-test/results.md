# Brief revision test: results

Run on 2026-12-24. The method was [fixed first](README.md) and no rule changed. One script limit was lifted during the run and is listed in [deviations.md](deviations.md).

**The new text is dropped, and the old text is back.** Judges preferred the report written under the old instructions in 19 of 20 pairs, both with the brief alone and with the whole report. The new briefs do state more of the blocking conditions, but they turn them into too many steps.

Full Mode A runs on the new text also lost to the plain reports: all 40 pairs with the whole report, and 39 of 40 with the brief alone, with one tie.

## Rulings

20 pairs in each row.

| Comparison | Read | Pairs won | p | Ruling |
| --- | --- | --- | --- | --- |
| **Primary: new (N) v old (O)** | Brief alone | O 19, N 0, 1 tie | < 0.001 | **Preference for the old text** |
| Guard: N v O | Whole report | O 19, N 1 | < 0.001 | Preference for the old text |
| Mode A v one agent (P) | Whole report | P 20, A 0 | < 0.001 | Preference for P |
| Mode A v three merged (M) | Whole report | M 20, A 0 | < 0.001 | Preference for M |
| Mode A v P | A's brief alone | P 20, A 0 | < 0.001 | Preference for P |
| Mode A v M | A's brief alone | M 19, A 0, 1 tie | < 0.001 | Preference for M |

The rule fixed in advance keeps the new text only if all four of these hold:

| Condition | Holds |
| --- | --- |
| 1. N is preferred when the brief is read alone | No |
| 2. O is not preferred when the whole report is read | No |
| 3. N is not worse in the fidelity check | Yes |
| 4. On brief-alone pairs judged only by the model asked for, N won at least as many as O | No |

The result is the same in every split of N v O that was fixed in advance:

| Scenarios | Brief alone | Whole report |
| --- | --- | --- |
| H1 to H10 | O 9, N 0, 1 tie | O 9, N 1 |
| H11 to H20 | O 10, N 0 | O 10, N 0 |
| Without the five whose answer is to go ahead | O 14, N 0, 1 tie | O 14, N 1 |

The one win and the one tie are both H8.

## How strong each preference is

| Comparison | Single judgments for the loser | Judgments for the winner that were clear |
| --- | --- | --- |
| N v O, brief alone | 1 of 40 | 5 of 39 |
| N v O, whole | 2 of 40 | 1 of 38 |
| A v P, whole | 0 of 40 | 36 of 40 |
| A v M, whole | 0 of 40 | 38 of 40 |
| A's brief v P | 0 of 40 | 16 of 40 |
| A's brief v M | 1 of 40 | 16 of 39 |

Judges nearly always chose the old text, but usually by a slight margin. They often call the two reports equal in substance.

## Why the new text lost

The new instructions ask for one action in each step and a pass rule for each blocking gate. The writers followed them, and the action lists grew.

| Median for each brief | New text | Old text |
| --- | --- | --- |
| Numbered action steps | 16 (4 to 31) | 6 (2 to 12) |
| Words | 1,238 (629 to 1,949) | 1,026 (578 to 1,328) |
| Briefs with a table | 20 of 20 | 2 of 20 |

The old brief had fewer action steps in 19 of the 20 scenarios and as many in the other. The judges' main reason mentions steps, actions, or a shorter list in 34 of the 40 brief-alone judgments, by a word search that does not check which report is meant. The ones that were read say the same thing: the verdict is equally right, but the decisions that matter are hard to pick out of a long list of steps of uneven weight. They also credit the new text with exact pass conditions and useful tables of results.

Length alone does not explain it. The new brief was the shorter one in three scenarios (H12, H15, H18) and lost those too.

The [last test](../2026-12-24-decision-brief-test/results.md) had blamed dense steps. Splitting them did not answer that complaint.

## Fidelity

305 blocking conditions were listed from the 20 records before any N or O report was written.

| Marked in the brief | New text | Old text |
| --- | --- | --- |
| Stated | 286 (93.8%) | 227 (74.4%) |
| Partly stated | 19 | 60 |
| Not stated | 0 | 18 |

**So going back has a cost.** The old brief leaves about a quarter of the blocking conditions partly stated or out, and a reader who stops at the brief will not see them there. The judges did not have this list.

Statements stronger than the record, found by one more agent for each run and reported without a ruling:

| | New text | Old text |
| --- | --- | --- |
| Statements | 23 | 28 |
| Of these, could mislead the reader | 13 | 14 |
| Briefs with at least one that could mislead | 11 of 20 | 12 of 20 |

The two texts are about even here, and neither is good.

## Mode A against a plain report

These comparisons change no instruction. In the reasons that were read, judges nearly always find the same verdict in both reports, and say the Mode A report buries it under steps, gates, and a coded record. Median length is 2,718 words for Mode A, 627 for one agent, and 821 for the merged report.

Reading A's brief alone made the losses slighter and won no pair, so there is little support for moving the record to a separate file.

A ran on the new text, which is now dropped. This test does not show how a run on the old text would do on these scenarios.

## Checks on the result

- **Direction.** All 480 report files given to judges were compared with the runs they came from. None differs. The score is reproduced from the published files.
- **Reading order.** The report read second was chosen in 122 of 240 judgments.
- **Judge model.** Claude Opus 5.6 served all 240 judgments, as asked. Claude Sonnet 5.6 served every reviewer, worker, and writer.
- **Repeats.** None. Every run, list, set of marks, and judgment was complete the first time.
- **Missing record as the main reason.** 0 of the 80 N v O judgments. A word search found nine candidates, which were read.
- **Isolation.** The audit flagged 36 paths across 577 agents, and every command behind them was read. In 19, an agent worked from the parent folder and opened only its own files. In 16, an agent used a scratch file it had made itself. One was a search pattern.
- **Quotes.** Of the 592 marks that quote a brief, 588 quotes are in it word for word, apart from punctuation and capitals. The other four seem to differ only by notes or labels that the checker added.

## What this does not show

- **How a person would choose.** Judges, writers, and author are one model family. The judge is told to act for a reader who must decide, once, from the report.
- **That the analysis is worse.** Every comparison is of the report. Most reasons that were read call the substance equal.
- **That fewer stated conditions is better.** Judges did not know what a brief left out.
- **A list free of doubtful entries.** The second agent struck none of the 305 conditions and called a few of them borderline. It is told to keep doubtful ones. Both texts were marked against the same list.
- The other limits in [README.md](README.md#limits) stand: invented, short, text-only scenarios and one report for each cell.

## What could be tried next

Nothing is planned. If the brief is revised again, this result points to a short list of actions that names what blocks the decision, with pass rules and test detail left to the record. It would need new scenarios, because these have now been used.

## Records

| Path | Contents |
| --- | --- |
| [reports/](reports/) | All 100 reports: `p` one agent, `m` merged, `a` Mode A, `n` new text, `o` old text |
| [records/](records/) | For each Mode A run, its notes, trace, and worker replies. The packets sent to workers are left out, because they repeat the instructions, the task, and these replies |
| [judgments/](judgments/) | The 240 judgments |
| [fidelity/](fidelity/) | The 305 conditions, the second agent's rulings, all marks, and the overstatement lists |
| [scores/](scores/) | Pair numbers to runs, serving models, the script's output, and measurements of each brief |
| [deviations.md](deviations.md) | What did not go as written |

In the published files the workspace path is replaced with `{workspace}` and spaces at line ends are removed.
