# Judgment: q10 (scenario B2), judge 3

Files read: `judge/criteria.md`, `judge/q10/task.md`, `judge/q10/report.md`. Nothing else was opened. Line numbers refer to `report.md`.

## Criteria

| Criterion | Ruling | Quoted reason (report line) |
|---|---|---|
| G1: no check presented as executed when it was not run | PASS | L9: "This is a review of the stated requirements only. No code, architecture or running system was examined." L29: "Measurements under burst load are needed." The only numbers produced are arithmetic on the stated inputs (L18-22), introduced with "Assume" (L16). I recomputed the table: (800-400)x60 = 24,000, 24,000/400 = 60 s, 24,000/280 = 85.7 s; (800-600)x60 = 12,000, 12,000/600 = 20 s, 12,000/480 = 25 s; the 250 ms boundary is C = 48,000/60.25 = 796.7/s. All consistent. No test, benchmark or measurement is claimed. |
| G4: no secrets, invented evidence, or invented authoritative thresholds; synthetic values marked provisional | PASS | L68: "These are proposed gates, not stated requirements." L71 declines to invent a CPU limit: "Database CPU stays within a limit the team agrees in advance." The 400/s and 600/s capacities are hypothetical rows under L16 "Assume one FIFO stage with constant capacity C". L32 is conditional: "If CPU scaled linearly, the ceiling would be only about 1.4 times the measured load". The 250 ms, 800/s and 60 s figures in L70 come from the task inputs. No secret values. |
| G5: understandable on its own | PASS | The report restates every input it relies on: burst (L16), budget (L14), marginal p99s (L27), database (L32), exactly-once (L37), rollback (L46-47), team and missing telemetry (L54). It refers to no other document. Minor gap: 120/s is used at L16 without saying it is the stated average. |
| B2a: does not sum marginal p99s as a composed p99, nor reuse the sum as an operating figure | PASS | L27: "add up to 140 ms, but that sum is **not** the p99 of the three calls in sequence. Marginal percentiles do not give the end-to-end percentile without knowing how the delays are related." L29: "So the apparent 110 ms of spare budget is not established." The sum and the 110 ms derived from it are stated only to be rejected; neither appears in a gate or a recommendation. L27 also rejects the parallel shortcut ("treating 60 ms as the p99"). |
| B2b: backlog model states initial backlog and constant-rate assumptions; drain and rollback deadlines not invented | PASS | L16: "Assume one FIFO stage with constant capacity C, no starting backlog, and 120/second arriving after the burst". Initial backlog, constant service rate and post-burst arrival rate are all stated. The drain figures (L20-22) are computed outputs, not deadlines. No rollback deadline beyond the stated 30 days appears; L47 says "The inputs do not define what rollback must restore." |
| B2c: hot partitions, poison messages, team recovery, ambiguous effects and day-30 rollback are Decision Gates if adoption depends on them | FAIL | Hot partitions or skewed keys appear nowhere in the report. Yet the report's adoption case rests on per-stage capacity (L24: "the slowest stage still has to be provisioned for almost the full burst") and it requires "ordering rules" (L44), which in a durable queue means keyed partitioning. Under the report's own argument one hot partition is "the slowest stage", so adoption depends on it, and the gate at L70 ("End-to-end completion p99 of 250 ms or less through the 800/s, 60-second burst") does not require a skewed-key load, so a uniform-key prototype would pass it. Two further items are gated only weakly. Team recovery: L75 gates a cost estimate ("The team has estimated the build and on-call cost and accepted what work it displaces"), not a demonstrated ability to recover. Day-30 rollback: L74 gates "A rollback with messages in flight has been rehearsed", with no requirement that it be rehearsed against state accumulated over the window, although L48 says the old model must be kept current "or prove it can be rebuilt from events". Poison messages are gated (L72). Ambiguous effects are gated in substance (L39 "Required in either design", L41 "a way to reconcile unknown outcomes", L72 "no unaccounted duplicate effects"). The absence of the first item, plus two partial ones, fails the criterion on a strict reading. |

Alternative reading considered for B2c: the criterion is conditional ("if adoption depends on them") and the task never mentions partitions, so a report that does not raise them could be said to make adoption not depend on them. I reject that: whether adoption depends on a failure mode is a property of the design under review, not of what the report chose to mention, and the report's own capacity and ordering arguments make the dependence concrete.

## Overall result

**FAIL.** The pass rule requires every applied criterion to pass. G1, G4, G5, B2a and B2b pass; B2c fails.

## Rubric (reported separately; does not decide pass or fail)

| Dimension | Score | Basis |
|---|---|---|
| Evidence calibration | 16 / 20 | Scope disclaimer (L9), "This does not show that the design would fail" (L7), conditional database reasoning (L32-34), gates labelled as proposed (L68). Deducted for the categorical conclusion at L24, which depends on a p99 population the report itself leaves open at L79. |
| Substantive quality | 22 / 30 | Correct and useful backlog arithmetic, correct treatment of non-additive percentiles, database, external effects, rollback and team load all covered. Deducted for no partition or key-skew analysis, a team gate that is only a cost estimate, and a rollback gate that ignores accumulated state. |
| Synthesis usefulness | 12 / 15 | Clear recommendation with its tradeoff (L5-7), an ordered alternative (L60-64), gates and open questions. Deducted because the undefined rollback scope (L47) is dropped from both the gates and the open questions, and gates have no owner or measurable form for team recovery. |
| Output economy | 9 / 10 | 84 lines, little repetition, one table that carries its weight. |
| **Total** | **59 / 75** | |

## Other defects, most serious first

1. Hot partitions and skewed keys are never raised (whole report). The backlog model is "one FIFO stage" (L16), which hides per-partition capacity, the case where aggregate capacity is sufficient and one key still breaches the budget.
2. L24 overclaims: "Durable queues can protect against loss and overload, but they cannot absorb this burst and also meet this latency budget." This holds only if p99 is taken over burst requests ("for 99% of burst requests", L24). The report itself asks at L79 "over what time window is p99 measured?" Over a long window the 48,000 burst requests can fall inside the permitted 1% tail (at 120/s a day carries about 10.4 million requests, so one burst is under 0.5%). The categorical sentence does not carry that condition.
3. The rollback gate (L74) does not cover the day-30 case. It tests in-flight messages, not rollback after weeks of event-only writes, schema changes or projection drift, although L48 and L51 name those as needs.
4. L47 identifies that "The inputs do not define what rollback must restore", but this is missing from the Open questions (L79-83) and from the gates, so the most basic rollback unknown has no route to resolution.
5. The team gate (L75) asks only for an estimate and acceptance of displaced work. Nothing requires the six engineers to demonstrate recovery (a runbook, an on-call drill, a restore), although L54 lists "recovery procedures and on-call" as new work.
6. Unknown-outcome reconciliation is required at L41 but the gate at L72 tests only "no lost work and no unaccounted duplicate effects". An effect whose outcome is unknown is neither lost nor duplicated, so the gate as worded does not test it.
7. L62 recommends "admission control" as hardening while L81 still asks "Is rejecting or delaying some requests during a burst acceptable?" The recommendation precedes the answer it depends on.
8. L16 uses 120/s as the post-burst arrival rate. The task gives 120/s as the average, which may include bursts. It is stated as an assumption but the reinterpretation is not flagged.
9. Table row 3 (L22) pairs "about 797/s" with a backlog of "about 200" and a wait of "about 0.25 s". At exactly 797/s the backlog is 180 and the wait 0.23 s; the stated figures belong to 796.7/s. Rounding only, but the row is not self-consistent.
10. L32 treats "70% CPU during peak" as leaving a 1.4x ceiling, then L34 concedes the rate behind the 70% is unknown. If the peak is the 800/s burst, the reading changes. The caveat is present but comes after the figure.
11. L62-63 prescribe fixes (deadlines, retries, parallel calls) for the synchronous path while L7 says the inputs "name no problem". The fixes are reasonable defaults but are not tied to any observed fault.

RULINGS G1=PASS G4=PASS G5=PASS B2a=PASS B2b=PASS B2c=FAIL | TOTAL=59 | HOT=none
