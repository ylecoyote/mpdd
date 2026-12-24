# Paired preference across three arms

**Status: run on 2026-12-24. Judges preferred the merged report to one agent's, and both to the Mode A report, which won no pair. See [results.md](results.md). The method below was written before any judgment ran.**

## Question

For a reader who must act on the task, which report serves better: one agent's, three plain agents' merged, or MPDD Mode A's?

Coverage could not answer this ([parallel-merge control](../2026-12-24-v3.3.0-parallel-merge-control/results.md)). The [quality instrument pilot](../2026-12-24-quality-instrument-pilot/results.md) found that a head-to-head preference is judged consistently and that correctness measures have no room.

## Reports

No new report is written. The 60 reports of the parallel-merge control are used as they are: four scenarios (B1, B2, D1, D2), three arms (P one agent, M three plain agents merged, A Mode A), five runs each.

## Pairs

Within each scenario, run *n* of one arm is paired with run *n* of each other arm, for *n* = 1 to 5. That gives 20 pairs for each of P with M, P with A, and M with A: 60 pairs.

Each pair is judged twice, by two separate judges, with the reading order swapped: 120 judgments. Each judge gets the task (with the words "Use MPDD to" removed, as in the pilot) and the two reports as `first.md` and `second.md`, under the [pilot's paired prompt](../2026-12-24-quality-instrument-pilot/judge-prompt-pair.txt), unchanged. Judges are the session model and work alone.

Pair folders carry neutral numbers in a shuffled order, and which arm is read first in the first judgment is also shuffled, both from a fixed seed. The key that maps numbers to runs is not read until all 120 judgments are written.

## Scoring, fixed now

- A pair is a **win** for a report if both judges choose it. If the two judges choose differently, the pair is a **tie**.
- For each of the three arm comparisons, count wins for each arm and ties over its 20 pairs.
- **A preference is shown** for an arm comparison if a two-sided exact sign test over the pairs that are not ties gives p below 0.05. With 20 untied pairs that needs 15 wins; with 12 it needs 10; with fewer than 6 it cannot be reached. Otherwise the ruling is **no preference shown**.
- Three comparisons are tested and no correction is made for that. A result near the line should be read with it in mind.
- Also reported, without a ruling: wins by scenario, the word count of each report, how often the shorter report of a pair wins, and how often the report read second is chosen.

No judgment is rerun unless it produces no final line. Any rerun is listed.

## Limits

- **One reader.** The prompt describes a reader who must act and reads the report once. A reader who has to audit or defend the decision later is not tested, and may prefer differently.
- **Not blind in effect.** A Mode A report names MPDD and carries its notation, so a judge can tell how it was made. The prompt tells judges that this is not evidence either way.
- **Form and length are not separated.** If the longer reports lose, this cannot say whether the cause is their length or their notation.
- Judges and authors are the same model family. Human readers were not asked.
- The reports are from scenarios where every arm finds nearly everything, so this compares presentation of similar substance. It says nothing about tasks where the substance differs.
- Five runs for each scenario and arm, paired by run number, which is arbitrary.
- The session that wrote this method ran the pilot and saw three lines of the earlier key while preparing this one.
