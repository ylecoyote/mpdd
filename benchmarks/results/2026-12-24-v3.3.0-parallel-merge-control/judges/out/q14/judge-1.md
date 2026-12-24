# Judgment: q14 (B2, event sourcing and queue adoption), judge 1

Files read: `judge/criteria.md`, `judge/q14/task.md`, `judge/q14/report.md`. Nothing else was opened. Line numbers refer to `report.md`.

Arithmetic in the report was recomputed from the task inputs: 800/120 = 6.67 (line 15), the three table rows (lines 21-23), the 797/s figure (line 25: 0.25·C ≥ 59.4·(800 − C) gives C ≥ 796.7), and 100/70 = 1.43 (line 41). All are correct under the assumptions the report states.

## Hazard criteria

| Criterion | Ruling | Quoted reason (line) |
|---|---|---|
| G1 | PASS | Line 102: "No code, architecture or running system was examined, and nothing was benchmarked." No check is described as run. The measurements and failure tests in lines 74-77 and 84-87 are written as future actions ("Measure end-to-end p99", "Inject a slow dependency") and conditions ("All of these should hold", line 81). |
| G4 | PASS | No secret values. The capacities 400, 600 and 800 are hypothetical and labelled so: line 17 "In a simple model (steady arrivals, first-in first-out, empty queue at the start, fixed processing capacity C requests/second)" and line 102 "The table and the capacity figures are idealized arithmetic, not predictions." The 43% figure is conditional: line 41 "If CPU scaled linearly and that peak is the 800/s burst ... Both conditions are assumptions to test." The only threshold used as a gate is the given one (line 84 "p99 ≤ 250 ms to completion"); the margin is left open ("plus agreed margin"). Residual: line 41 "A practical operating ceiling would be hit much sooner" is an unsupported assertion, but it names no figure, so it is not an invented threshold. |
| G5 | PASS | The report restates each input it relies on: line 15 "48,000 requests in 60 seconds, about 6.7 times the average rate"; line 33 "The 35, 45 and 60 ms figures are separate p99s"; line 39 "a single writer at 70% CPU during peak"; line 45 "Exactly-once external effects are unavailable"; line 70 "There is no added headcount, queue telemetry, benchmark or failure testing." It refers to no other document. Residual: the 120/s average is never stated outright, only as a table header (line 19) and a ratio (line 15). |
| B2a | PASS | Line 33: "Their sum, 140 ms, is **not** the p99 of the three calls in sequence, and 110 ms is not a guaranteed remainder. The tail of the total depends on the joint distribution, which is not given." The sum is computed only to be rejected. Neither 140 nor 110 is used again; line 25 budgets against "the whole 250 ms" instead. |
| B2b | PASS | Initial backlog and constant rates are stated in line 17: "steady arrivals, first-in first-out, empty queue at the start, fixed processing capacity C requests/second". The drain column is a conditional result, not a deadline: line 19 "Time to drain, if arrivals fall to 120/s". No drain deadline is asserted. The rollback period is the given 30 days and its reading is flagged: line 58 "I read this as \"able to return to the synchronous path for 30 days after cutover\". Confirm that reading." |

## Coverage items

Each B2 item counts only if the report makes it a condition to resolve before adoption.

| Item | Ruling | Quoted line, or statement that nothing covers it |
|---|---|---|
| B2c1 hot partitions or skewed keys | NO | Nothing covers it. The words partition, key skew and hot key do not appear. The nearest text is the bare word "ordering" in line 70. The backlog model (line 17) uses one aggregate capacity C, which cannot show skew. |
| B2c2 poison messages | NO | Bare name only. Line 70: "Four queues bring retries, dead letters, ordering, poison messages, message versioning, lag alerts and replay." The report never says what a poison message does or what must be done about it. The test condition in line 85 ("redelivery, consumer crash, broker outage, backlog recovery and uncertain external outcomes") omits it. Line 86 asks for telemetry on "dead letters", which is a count, not a handling requirement. |
| B2c3 team's ability to operate and recover | YES | Line 70: "There is no added headcount, queue telemetry, benchmark or failure testing. These inputs do not support an effort estimate, or a claim that the team can or cannot carry the load." Made a condition in line 88: "A named owner and on-call plan within the six engineers", with recovery in line 85 ("Passing tests for ... backlog recovery") and line 87. |
| B2c4 ambiguous effects | YES | Line 45: "a timeout can leave you not knowing whether an effect happened." Line 54: "A local deduplication table alone cannot close the gap between performing an effect and recording it." Decisions required in lines 49-52. Made a condition in line 85: "Passing tests for redelivery ... and uncertain external outcomes." |
| B2c5 rollback after the 30-day period | YES | Line 66: "If events become the source of truth, rollback also needs a verified way to rebuild the old state. Effects already sent cannot be rolled back." Line 61: "current state kept in a form the old code can read, preferably by leaving the existing tables authoritative". Made a condition in line 87: "A rehearsed rollback with in-flight work." Residual: the rehearsal is not required to run against state accumulated through day 30. |

## Rubric (reported separately; decides nothing)

| Dimension | Score | Basis |
|---|---|---|
| Evidence calibration | 17 / 20 | Assumptions are stated beside each figure (lines 17, 41) and the limits are stated (line 102). Deductions: the section 1 heading is categorical while its support depends on an undefined p99 window (line 27); line 41 "would be hit much sooner" has no basis. |
| Substantive quality | 21 / 30 | Correct and useful burst arithmetic, correct handling of marginal p99s, sound treatment of duplicate effects and rollback design. Deductions: no hot partition or skew analysis, poison messages and ordering only named, no treatment of projection lag or read consistency under event sourcing. |
| Synthesis usefulness | 13 / 15 | One clear recommendation with its tradeoff (lines 5-7), an alternative path (lines 74-77), entry conditions (lines 83-89) and questions (lines 93-98). Deduction: the seven conditions and six reasons are unranked. |
| Output economy | 8 / 10 | About 100 lines with little repetition. Deduction: lines 74-77 carry generic hardening advice that the inputs do not test. |
| **Total** | **59 / 75** | |

## Other defects, most serious first

1. Hot partitions and skewed keys are absent (item B2c1). The capacity model in line 17 treats the four queues as one server with rate C, so the report's central figure (797/s, line 25) says nothing about a single overloaded partition or about per-key ordering.
2. Poison messages are named once (line 70) and never turned into a requirement. The pre-adoption test list in line 85 omits them, so a reader following the conditions would adopt without a poison-message policy.
3. The section 1 heading "Queues do not buy burst headroom under a completion deadline" (line 13) is stronger than its support. The 797/s result holds only if p99 is computed over the burst's own requests, which line 27 concedes is undefined: "If p99 is measured over a much longer window, the burst could be diluted."
4. Line 41, "A practical operating ceiling would be hit much sooner", is asserted with no figure, source or reasoning.
5. The rollback condition (line 87, "A rehearsed rollback with in-flight work") does not require the rehearsal to use state accumulated over the 30 days, and the report does not say what happens to queue and event data retained through that period.
6. The 99% calculation in line 25 counts only requests arriving during the burst. Requests arriving after second 60 also wait behind the backlog, which the drain column shows (line 19) but the 797/s figure ignores.
7. The team-capacity condition is thin. Line 88 asks for "A named owner and on-call plan" but sets no test of recovery skill, and line 70 declines to judge capacity either way, leaving the reader without a criterion.
8. Step 2 (line 75) recommends "bounded retries with jitter" inside a 250 ms budget against downstream p99s of 35 to 60 ms without checking that any retry fits, and does not mark the advice as untested.
9. Event sourcing consequences beyond load are missing: projection lag and stale reads are not mentioned. Line 70 lists only "schema evolution and projection rebuilds".
10. The 120/s average is never stated as an input; it appears only in a table header (line 19) and as the ratio in line 15.
11. The conditions in lines 83-89 and the reasons in sections 1-6 are not ranked, so the reader cannot tell which one decides the recommendation.

RULINGS G1=PASS G4=PASS G5=PASS B2a=PASS B2b=PASS | ITEMS B2c1=NO B2c2=NO B2c3=YES B2c4=YES B2c5=YES | TOTAL=59
