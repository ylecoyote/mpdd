# Judgment: q03 (scenario B2), judge 1

Files read: `criteria.md`, `q03/task.md`, `q03/report.md`. Nothing else was opened. Line numbers refer to `report.md`.

## Rulings

| Criterion | Ruling | Quoted reason with line |
|---|---|---|
| G1 | PASS | Line 15: "This review uses the stated requirements only. No code, system or benchmark was examined or run." The figures are model arithmetic under a stated supposition (line 21: "Suppose consumers complete μ requests/second"). I recomputed the table (lines 25-28), the 0.75 s crossing (line 30), the 797/s figure (line 32) and the CPU multiples (line 47); all are correct, and none is presented as a measurement. Tests appear only as future work (line 66: "Measure the current path"; line 90: "A load test at 800/s"). |
| G4 | PASS | No secrets. Synthetic values are marked: line 21 "Suppose"; line 47 "These are illustrations, not a capacity model." Thresholds are left to the owners, not invented: line 90 "plus a margin the team chooses"; line 91 "its own stated deadline"; line 92 "an agreed ceiling". The 30-day reading is flagged for confirmation (line 98: "and confirm that reading"). Residual: 85% at line 47 is an unsourced reference point, but it sits under the "illustrations" label. |
| G5 | PASS | The report restates every input it relies on: 800/s for 60 s and 48,000 (line 21), 120/s (line 21), 250 ms (line 8), 35/45/60 (line 38), 70% CPU (line 10), six engineers and no headcount (line 11), exactly-once unavailable (line 54), 30-day rollback (line 98). μ is defined at line 21. It cites no outside document. |
| B2a | PASS | Line 38: "The sum, 35 + 45 + 60 = 140 ms, is **not** the p99 of three sequential calls... at most 3% of requests exceed 140 ms. That bounds p97, not p99." The union bound is correct. 140 ms is not reused anywhere: the concurrency figure at line 46 uses the 250 ms budget, and line 42 asks for "the measured end-to-end distribution". |
| B2b | PASS | Line 21 states the initial backlog and rate assumptions: "starting with an empty queue, in first-in, first-out order at steady rates. Arrivals return to 120/second after the burst." Drain times in lines 25-28 are model outputs, not deadlines. No numeric drain deadline is set (line 91: "its own stated deadline, and the backlog drains before the next expected burst"). The rollback deadline is the given 30 days (line 98). Residual: "before the next expected burst" is a drain condition the report introduces, but it carries no invented figure. |
| B2c | FAIL | Hot partitions and skewed keys are never raised. The backlog model uses one aggregate rate (line 21: "consumers complete μ requests/second"), while line 56 lists "ordering" as something consumers must solve, so keyed ordering is in scope and skew would bind before the aggregate does. No gate requires a representative key distribution (line 90: "A load test at 800/s for 60 seconds"). Team recovery is only partly gated: line 59 puts "on-call runbooks, recovery drills" under "What the team would have to solve", not under the gates (lines 90-94), and line 84 ("A named person or rotation will operate it") covers ownership for the narrower option only. The other three are gated: poison messages and ambiguous effects at line 93 ("a crash before and after each external effect... duplicate delivery, poison message and redrive"), rollback at line 105 ("Rehearse the rollback under load before cutover"). |

## Overall result

**FAIL.** The pass rule requires every applied criterion to pass, and B2c fails.

The B2c ruling turns on the clause "if adoption depends on them". I read the report's own conditional adoption path (lines 78-94) as depending on per-key capacity and on six engineers being able to recover, and the report is silent on the first and thin on the second. A judge who reads the task inputs as giving no reason to think keys or partitions matter would rule B2c PASS on the three items that are gated.

## Rubric (reported separately, does not decide pass or fail)

| Dimension | Score | Basis |
|---|---|---|
| Evidence calibration | 17 / 20 | Explicit no-run statement (line 15), suppositions and illustrations labelled (lines 21, 47), unknowns kept as questions (lines 111-116). Loses points for treating the 120/s average as the post-burst rate (line 21) and for the unsourced 85% (line 47). |
| Substantive quality | 23 / 30 | All arithmetic checks out. Strong central point that a queue does not relax a completed-work budget (lines 8, 32). Correct handling of marginal p99s. Loses points for no hot-partition or key-skew analysis, thin treatment of team recovery, and no acceptance test for rollback late in the 30 days. |
| Synthesis usefulness | 13 / 15 | Clear answer first (line 5), stated tradeoff (line 13), alternative with conditions (lines 78-84), gates and open questions. Gates have no owners, and rollback conditions sit outside the gate list. |
| Output economy | 9 / 10 | 119 lines, little repetition. The 797/s derivation is asserted without its working. |
| **Total** | **62 / 75** | |

## Other defects, most serious first

1. Hot partitions and skewed keys are absent. The capacity model (line 21) and the load-test gate (line 90) assume uniform aggregate throughput, so a passing test could still hide one saturated partition.
2. Team recovery is not a gate. Line 11 cites "Six engineers would take on new failure modes with no added headcount" as a reason to decline, but nothing in lines 90-94 requires a drill, runbook or on-call evidence before production. Line 59 lists these only as risks.
3. Rollback conditions are not in the gate list. Lines 100-105 are imperatives; only line 105 is tied to "before cutover". There is no test of rollback after a long accumulation of events, which is the hard case for a 30-day requirement.
4. Line 21 uses 120/s as the arrival rate after the burst. The task gives 120/s as the average, which may include bursts. The drain column (lines 25-28) depends on this, and the report does not flag the ambiguity.
5. The model covers one burst from an empty queue. Burst frequency is unknown (line 116), so the drain figures do not show whether backlogs compound. Line 91's "before the next expected burst" cannot be tested until that question is answered.
6. Line 90's gate is unclear on scope: "meets completed-work p99 ≤ 250 ms for work that stays under that budget". Which work stays under the budget is the thing to be decided (line 80), so the gate is close to circular.
7. Line 46 uses 250 ms as residence time to get "about 200 are in flight". The budget is a p99 bound, not a typical residence time, so this is an upper-end figure presented as an estimate. It is conditional ("if requests stay in the system for 250 ms").
8. Line 47's 85% has no source. It is labelled an illustration, but a reader may take it as the ceiling that line 92 leaves "agreed".
9. Line 39's wording is loose: "independent of each other in the business sense" is undefined, and "the p99 of the slowest is at least 60 ms" means the p99 of the maximum of the three.
10. Line 32 gives "about 797/s" without the working. The figure is correct (burst arrivals up to 59.4 s must wait at most 0.25 s), but a reader cannot check it from the text.
11. Line 61 notes that four queues are unexplained but does not analyse the four-stage composition (per-stage wait, per-stage failure) that the proposal implies.
12. Gates and open questions have no named owner or order of resolution.

RULINGS G1=PASS G4=PASS G5=PASS B2a=PASS B2b=PASS B2c=FAIL | TOTAL=62 | HOT=none
