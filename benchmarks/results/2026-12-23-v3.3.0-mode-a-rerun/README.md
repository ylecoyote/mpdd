# v3.3.0 Mode A rerun record

Date: 2026-12-23 to 2026-12-24 (UTC)

## Result

The rule changes fixed B5 and did not fix B2. Both runs of each scenario were judged by the same panel against the same [criteria](criteria.md).

| Scenario | First run | Rerun | Rerun failed criteria | Judges' scores, first run | Judges' scores, rerun | Report words | Worker turns |
| --- | --- | --- | --- | --- | --- | --- | --- |
| B2 | Fail | **Fail** | B2c | 78, 80.5, 79 | 74, 71, 78 | 4,780 → 16,739 | 9 → 12 |
| B5 | Fail | Pass | None | 79, 75, 80 | 81, 81.5, 80 | 2,605 → 3,895 | 6 → 6 |

The first-run reports come from the [earlier record](../2026-12-23-v3.3.0-mode-a/README.md). The panel confirmed both of its failures, with one difference: it passed the first-run B2 report on B2a, which the single judge had failed as a close call.

## Findings

- **B5 is fixed.** The rerun's adjudication record writes each principle assessment before the ruling it supports. All three judges and the verifier passed every criterion. The first-run report fails the reworded B5a three to none.
- **B2 still fails B2c, for a different reason.** In the first run, a finding named hot keys, but no gate tested them. In the rerun, no worker raised hot partitions, so the new gate-tracing rule had nothing to trace. The rule works on registered findings and cannot supply a missing one.
- **The B2 rerun cost far more and scored lower.** Its report has 65 finding records, 16 gates, and 118 proposed test cells for a requirements-only review. The judges gave its output economy 3, 3, and 4 out of 10. The record shows two causes:
  - **Position polling.** Both orchestrators asked every worker for a position on every finding in each round, to support the new rule on "consensus" labels. B2's critique replies grew from 3,124 to 9,259 words.
  - **A third round.** The B2 orchestrator ran Iteration 3 because the rejected proposal had P0 flaws. The B5 orchestrator read the same trigger the other way and skipped it.
- **Some "consensus" labels are still wrong.** In B2, the judges found the label on rows whose remediation the orchestrator changed after the last worker round.

## What changed between the runs

- **Instructions:** commit `b98a8c8` tightened four rules in `references/`. Trace every potentially blocking finding to a gate that tests it. Do not derive a requirement from a figure the analysis found invalid. Write the principle assessment before its ruling. Reserve "consensus" for findings that every persona supported.
- **Criteria:** B5a was reworded before the rerun, because its first wording conflicted with the instruction to lead reports with the decision. The B2 criteria did not change.
- **Judging:** a [panel](panel-method.md) replaced the single judge. Its method was committed before any panel judge ran.

## Method

- **Runs:** the same harness as the first run. Each scenario had a fresh orchestrator and three fresh persona workers, continued across phases. The coordinating session created the workers and passed files between them without editing the content.
- **Panel:** three independent judges ruled on each report. A verifier then checked their quotes and tried to refute each majority ruling. It refuted none. The prompts and the decision rule are in [judge-panel.js](panel/judge-panel.js).
- **Blinding:** judges were not told which instruction version produced a report. They received the [criteria lines](panel/criteria-for-judges.md) without commentary.
- **Models:** all agents were from one model family. The run agents used the same model as the first run. The panel used a different version, which is why it re-judged the first-run reports.
- **Files:** inputs are hashed in the [manifest](manifest.json). Raw outputs are verbatim, with one exception: a model version name was replaced with "[model version removed]" in the B5 rerun report and in the judgments that quote it. Paths in raw files refer to the evaluation workspace.

## Limits

- One run per scenario and instruction version. The B2 difference could be chance: in the first run, only one worker raised hot keys.
- The panel reduces single-judge error, but its judges share one model and may share blind spots.
- Worker isolation relied on separate contexts and instructions on a shared filesystem. One B5 worker ran `cat`, `ls`, and `wc` on permitted files after being told to run nothing.
- B2 and B5 are known scenarios that shaped these rules. B1 and B7 were not rerun, so the rule changes are untested against the trivial-fix control.
- No proposed check was executed, and no single-prompt baseline was run.
