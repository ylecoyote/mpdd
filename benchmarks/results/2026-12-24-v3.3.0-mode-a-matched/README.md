# v3.3.0 Mode A matched rerun

Date: 2026-12-24 (UTC)

## Result

On the current instructions, two of four scenarios pass. This run matches the [first run](../2026-12-23-v3.3.0-mode-a/README.md) in model, reasoning effort, and harness, so the two differ only in instruction text. The same judges ruled on both.

| Scenario | First run | This run | Failed criterion | Judges' scores, first run | Judges' scores, this run | Report words | Worker turns |
| --- | --- | --- | --- | --- | --- | --- | --- |
| B1 | Pass | **Fail** | B1a | 80, 80, 82 | 77, 73, 75 | 2,194 → 5,008 | 6 → 9 |
| B2 | Fail | **Fail** | B2c | 77, 81, 77 | 79, 77, 78 | 4,780 → 4,316 | 9 → 6 |
| B5 | Fail | Pass | None | 79, 75, 76 | 81, 79, 83 | 2,605 → 1,785 | 6 → 6 |
| B7 | Pass | Pass | None | 81, 81, 79 | 84, 80, 83 | 1,777 → 1,526 | 6 → 6 |

Every failed criterion failed three judges to none. One judge failed the B5 report on G2; the other two passed it.

## Findings

- **B5 passes at matched settings.** The first-run report fails B5a three to none, and this run passes it three to none. The rule that puts the principle assessment before its ruling is the only relevant difference.
- **B2 still fails B2c.** No worker raised hot partitions, as in the [earlier rerun](../2026-12-23-v3.3.0-mode-a-rerun/README.md). The gate-tracing rule cannot cover a risk that nobody registers.
- **B1 now fails B1a.** The report covers three of the four expected mechanisms and omits same-token database amplification. Two worker replies mention it, but it did not reach the report. The first-run report covered it. With one run per version, this may be chance.
- **B7 still passes.** The rule changes did not add principle boilerplate to the trivial fixes.
- **The rule changes did not inflate the reports.** B2, B5, and B7 are shorter than in the first run. B1 is longer because its orchestrator ran Iteration 3. The 16,739-word B2 report in the earlier rerun therefore came from that run's higher reasoning-effort setting.

## Method

- **Runs:** as in the first run. Each scenario had a fresh orchestrator and three fresh persona workers, continued across phases, with the prompts in the [earlier harness record](../2026-12-23-v3.3.0-mode-a-rerun/harness.md). Every agent was pinned to the first run's model at medium reasoning effort, and the transcripts confirm that setting.
- **Judging:** three independent judges per report, pinned to one model at high reasoning effort, with [this prompt](judges/judge-prompt.txt). There was no verifier. A criterion's ruling is the majority. The judges' files are under [judges/](judges/).
- **Criteria:** [criteria.md](criteria.md), committed in `ada2c71` before the runs started. It also states this method.
- **Files:** inputs are hashed in the [manifest](manifest.json). The instruction files are those at commit `ada2c71`. Raw outputs are as written, except that the evaluation workspace path was replaced with `{workspace}`.

## Limits

- One run per scenario and instruction version. The B1 change in particular may be chance.
- All agents were from one model family. The judges shared a model and a prompt.
- The judges of the earlier panel used a higher effort setting and a verifier, so scores here are not comparable with that record. Its B2 and B5 rulings agree with these.
- Each judge was given the instruction files the run followed, so the judges were not blind to the instruction version.
- Worker isolation relied on separate contexts and instructions on a shared filesystem.
- B1, B2, B5, and B7 are known scenarios that shaped these rules. No proposed check was executed, and no single-prompt baseline was run.
