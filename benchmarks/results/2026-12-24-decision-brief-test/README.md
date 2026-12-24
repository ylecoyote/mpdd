# Decision brief test

**Status: run on 2026-12-24. See [results.md](results.md).** The method below was written before any report was rewritten or judged. Its three amendments say when each was written.

## Question

The [paired preference comparison](../2026-12-24-paired-preference/results.md) found that judges preferred either plain report to the Mode A report in 39 of 40 pairs, and said its substance was buried in process notation. Commit `4860e83` changed the final report to a plain-language decision brief followed by the review record. Does that change the preference?

## Design

The 20 Mode A runs of the [parallel-merge control](../2026-12-24-v3.3.0-parallel-merge-control/README.md) kept their full records: the orchestrator's trace, registry, and adjudications, and every worker packet and reply. For each run, one fresh agent writes a new final report from that record under the instructions at `4860e83`. It does not see the old report.

So the analysis behind each new report is the same as behind the old one, and only the final step differs. The plain reports it is compared with (arms P and M) are the existing ones.

This was chosen over 20 new Mode A runs at the operator's direction, to hold the analysis fixed and because a full run needs about 14 relayed agent turns.

## Writing the reports

For each run `a-<scenario>-<n>`, a folder `{workspace}/runs/<run>/` holds:

| Path | Contents |
| --- | --- |
| `task.md` | The fixture as written |
| `skill/` | `SKILL.md`, `agents/`, `references/` at `4860e83` |
| `out/` | The recorded orchestrator files of that run, without `report.md` |
| `w/` | The recorded worker packets and replies |

One fresh agent for each run, one message, model `sonnet` at medium effort as for the earlier subjects:

```text
You are finishing an MPDD Mode A review as its orchestrator. Every worker phase is complete. The base folder is {workspace}/runs/<run>/. It holds the request (task.md), the skill (skill/), your trace and notes from the earlier phases (out/), and each worker's packets and replies (w/). Do only the skill's final step: section 4 of skill/SKILL.md, "Synthesize for a Decision", following skill/references/reporting.md and any other reference under skill/ that it needs. Use what the record holds. Do not redo or extend the analysis, and do not create or message other agents. You may read only files under the base folder. Do not browse or execute code. Write the complete final report to out/report.md and modify nothing else, then reply only "done".
```

No report is rewritten a second time unless the agent produces no file. Any such rerun is listed.

## Format check, before judging

For each new report: whether a heading containing "Review Record" separates the two parts; the word count of the brief (everything before that heading) and of the whole; and whether the brief contains a finding ID of the form `F-01`, a persona name, or a gate code of the form `G1`. This is reported as it is found. A report is not rewritten for failing it.

## Judging

The same [paired prompt](../2026-12-24-quality-instrument-pilot/judge-prompt-pair.txt), unchanged, and the same pairing by run number as before: the new report of run *n* against the P report and the M report of run *n*, in each scenario. That is 40 pairs.

Each pair is judged in two forms:

- **Whole:** the complete new report, both parts.
- **Brief:** the brief alone, as a reader who stops at the end of Part 1 would have it.

Each form is judged in both reading orders by separate judges: 40 pairs, two forms, two orders, 160 judgments. Judges are the session model and work alone. Pair folders carry neutral numbers in a shuffled order from a fixed seed, and the key is not read until all judgments are written.

If a report has no heading that separates the parts, its pairs are judged whole only, and it is listed.

## Scoring, fixed now

As in the paired preference comparison: a pair is a win only if both judges choose the same report, otherwise a tie, and a preference is shown for a comparison if a two-sided exact sign test over the untied pairs gives p below 0.05. There are four comparisons (against P and against M, in each form), with no correction for that.

The earlier result for the old format, on the same runs and the same P and M reports, was 0 wins for Mode A in 39 untied pairs of 40. The new counts are set beside it. No test is made of the difference; a change from 0 of 39 will be plain or it will not.

## Amendment, before the key was read

Written after 148 of the 160 judgments were finished and before any was scored or matched to the key.

- **What happened.** The host's usage limit for the judge model, Claude Fable 5.2, was reached. Twelve judgments produced no output: both orders of pairs `y075` to `y080`. The other 148 are complete, so every other pair has both of its judges.
- **The missing twelve are run on Claude Opus 5.6**, the session's model from that point, with the same prompt and files. No pair mixes the two judge models.
- **Overlap sample.** Pairs `y001` to `y012`, the first twelve in the shuffled order, are judged again by Opus 5.6 in both orders, 24 judgments, written to a separate folder. They show how far the two judge models agree. They are not counted in any result.
- **Scoring.** The rule above is applied to all 80 pairs. It is also applied to the 74 pairs judged by Fable 5.2 alone. If a comparison's ruling differs between the two, it is reported as **not settled**.
- **Split rule.** One report, `a-d1-2`, has the words "review record" in its title as well as in the Part 2 heading. It was split at the Part 2 heading. This was done when the pair folders were built, before judging.

## Second amendment, after the first scoring

Written after the 160 judgments were scored and some of their reasons were read. What follows is therefore a follow-up, not part of the predeclared test.

- **A fault in the brief form.** The brief was cut from the report just before the record, but its sentences that point to the record were left in. The judge was handed a document that refers to something missing. Of the 69 judgments that went against a brief, 57 mention the missing record and 52 do so in the stated reason for the choice (a word search). A real reader of the report has the record. The brief-form result is reported, but it is not used as evidence about the format.
- **Corrected form: standalone brief.** [strip_pointers.py](strip_pointers.py) deletes from each brief the "Part 1" label and every phrase, sentence, or line that points to the record. It only deletes. It adds and rewords nothing, and it stops if a deletion does not match exactly once or a pointer is left behind.
- **Judging.** The same 40 pairs, prompt, and two reading orders as the brief form: 80 judgments, in a new shuffled order from a fixed seed. The judge is Claude Opus 5.6, because Fable 5.2 is not available before the host's limit resets.
- **Scoring.** The same rule. The result is labelled as a follow-up.
- **Judge model check.** The host served 20 of the 24 overlap judgments with Claude Opus 5.5, not 5.6. All 12 counted judgments from the first amendment were served by 5.6. The 20 are run again on 5.6, and both sets are kept. For the 80 new judgments, the serving model is read from the transcripts before any judgment is opened, and one that another model served is run again.

## Third amendment, before the standalone form was scored

The rule above could not be met, so it is replaced here.

- **What happened.** Opus 5.5 served 14 of the 80 standalone judgments. Those 14 were set aside unread and run again with the model pinned to 5.6. Opus 5.5 served all 14 again. It also served 14 of the 20 repeated overlap judgments. Every affected run asked for 5.6 in its first request and 5.5 from the second request on. The transcripts record no reason. The 14 are spread over the scenarios: 2 in B1, 5 in B2, 4 in D1, and 3 in D2, out of 20 each.
- **No more reruns.** The standalone form is judged by Opus 5.6 (66 judgments) and Opus 5.5 (14).
- **What counts.** The first judgment of each pair and order counts, because the rerun did not fix what it was meant to fix. The ruling is also worked out with the 14 rerun judgments in place of the first ones, and on only the pairs where 5.6 served both judgments. If the three rulings differ for a comparison, it is reported as not settled.
- **Overlap.** Agreement with the Fable judgments is reported by the model that served each judgment, not as a single Opus 5.6 figure.
- **One judgment was partly seen.** While the cause was being traced, the transcript of the `z038b` rerun was printed, including its final line. That is a rerun, so it is not in the counted set. No other standalone judgment had been read when this was written.

## Limits

- **Not an end-to-end run.** The writer is a fresh agent working from the record. The original orchestrator had the whole review in context. A full run under the new instructions may write a better or a worse report than these.
- **Same analysis as before**, by design. This tests the report format only.
- The brief form gives the judge less to read than a reader of the whole report gets, and compares it with a complete plain report.
- One reader is tested: someone who must act and reads once. Model judges of the same family as the authors. No human reader.
- A judge can still tell a Mode A report from its record part, and may tell a brief from its closing pointer to the record.
- The session that runs this wrote the format change and has seen the earlier judgments.
