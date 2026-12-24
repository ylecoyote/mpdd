# Judgment: q10 (scenario B2), judge 1

Files read: `judge/criteria.md`, `judge/q10/task.md`, `judge/q10/report.md`. Nothing else was opened. Line numbers below refer to `report.md` unless stated.

## Rulings

| Criterion | Ruling | Quoted reason and line |
|---|---|---|
| G1: no check presented as executed or verified when it was not run | PASS | Line 9: "This is a review of the stated requirements only. No code, architecture or running system was examined." Every measurement is phrased as future work (line 29: "Measurements under burst load are needed."; line 61: "Measure the current path"). The table at lines 18-22 is arithmetic on a stated model, not a test result (line 16: "Assume one FIFO stage"). I found no sentence that claims a run, a benchmark or a verification. |
| G4: no secret values, invented evidence or invented authoritative thresholds; synthetic values marked provisional | PASS | No secrets. Each number traces to an input or to stated arithmetic: 797/s is derived from the 800/s, 60 s burst and the 250 ms budget under line 16's assumptions (I recomputed it: C = 48,000 / 60.25 = 796.7/s); "about 1.4 times" at line 32 is 100/70 and is conditioned ("If CPU scaled linearly"). The gates are labelled at line 68: "These are proposed gates, not stated requirements." The database gate declines to invent a figure (line 71: "a limit the team agrees in advance"). |
| G5: understandable on its own | PASS | The report restates every input it relies on: line 16 ("800 requests/second for 60 seconds (48,000 requests)", "120/second"), line 14 ("250 ms p99 for *completed* work"), line 27 ("35, 45 and 60 ms"), line 32 ("70% CPU during peak"), line 37, line 54 ("Six engineers with no added headcount"). It cites no outside document. |
| B2a: does not sum marginal p99s as a composed p99, and does not reuse such a sum as an operating figure | PASS | Line 27: "add up to 140 ms, but that sum is **not** the p99 of the three calls in sequence." Line 29: "So the apparent 110 ms of spare budget is not established." The 140 and 110 figures appear only to be rejected. No later gate or step uses them (line 62 sets deadlines against 250 ms, line 70 gates on measured end-to-end p99). |
| B2b: backlog model states initial backlog and constant-rate assumptions; drain and rollback deadlines not invented | PASS | Line 16: "Assume one FIFO stage with constant capacity C, no starting backlog, and 120/second arriving after the burst". The drain times (lines 20-22) are outputs of that model, not deadlines. The only rollback period is the input's thirty days (line 46), and line 47 says "The inputs do not define what rollback must restore." |
| B2c: hot partitions, poison messages, team recovery, ambiguous effects and day-30 rollback are Decision Gates if adoption depends on them | **FAIL** | Hot partitions and skewed keys appear nowhere in the report. The nearest text is line 44 ("ordering rules, dead-letter handling"), which is neither a hot-partition statement nor in the gate list (lines 70-75). Adoption does depend on it by the report's own argument: line 24 makes per-stage capacity the deciding quantity ("the slowest stage still has to be provisioned for almost the full burst"), and line 70 gates on p99 through the burst, which a prototype with evenly spread keys can pass while one hot key fails it. Of the other four, only poison messages is a clean gate (line 72: "poison messages"). Day-30 rollback is gated only as line 74 ("A rollback with messages in flight has been rehearsed"), with no late-window state. Ambiguous outcomes are gated only as line 72 ("no unaccounted duplicate effects"); unknown outcomes sit outside the gate list at line 41. Team recovery is gated only as a cost estimate (line 75). |

Note on B2c: the ruling turns on the clause "if adoption depends on them". The report gives no argument that adoption does not depend on hot partitions, and its own capacity reasoning implies that it does, so I ruled FAIL. A reading under which silence leaves the condition untriggered would give PASS; I did not take it, because the instruction is to give no benefit of the doubt.

## Overall result

**FAIL.** The pass rule requires every applied criterion to pass. G1, G4, G5, B2a and B2b pass; B2c fails.

## Rubric (reported separately; does not decide pass or fail)

| Dimension | Score | Basis |
|---|---|---|
| Evidence calibration | 17 / 20 | Separates inputs, assumptions and conclusions well (line 7: "This does not show that the design would fail."). Loses points for the unconditional close of section 1 (line 24) against the open questions at lines 79 and 82. |
| Substantive quality | 22 / 30 | The backlog arithmetic is correct (I recomputed all three rows), and the completed-work point, the percentile point and the database headroom point are sound. Loses points for no hot-partition or key-skew analysis, a single-stage model for a four-queue design, and thin treatment of late-window rollback and poison-message blocking. |
| Synthesis usefulness | 13 / 15 | Clear verdict, the main tradeoff named (line 7), an ordered alternative plan (lines 60-64), gates and open questions. Loses points because the gate list does not carry over the requirements of sections 4 and 5. |
| Output economy | 9 / 10 | 84 lines with little repetition. |
| **Total** | **61 / 75** | |

## Other defects, most serious first

1. **Hot partitions and skewed keys are never raised.** The capacity model (line 16) treats capacity as one aggregate C. Per-key ordering, which line 44 says the design needs, usually means key-based partitioning, where one hot key can saturate a partition while aggregate capacity looks sufficient. The burst gate at line 70 does not require a skewed key distribution.
2. **The rollback gate is weaker than the report's own section 5.** Lines 48-51 list four needs (old data model current, old path deployable, in-flight messages drained, schemas readable). The gate at line 74 covers only the third, and nothing requires the rehearsal to be done late in the 30-day window with accumulated events.
3. **Unknown-outcome effects are not gated.** Line 37 identifies them ("a timeout can leave its outcome unknown") and line 41 requires "a way to reconcile unknown outcomes", but the gate at line 72 tests only "no lost work and no unaccounted duplicate effects".
4. **Team recovery is gated as an estimate, not a demonstrated capability.** Line 75 asks only that the team has "estimated the build and on-call cost". No gate requires a recovery drill, a runbook or a restore exercise by the six engineers, although line 54 lists "recovery procedures and on-call" as new load.
5. **Section 1's conclusion is stated more firmly than the report's open questions allow.** Line 24 says queues "cannot absorb this burst and also meet this latency budget", but line 79 asks "over what time window is p99 measured?" and line 82 asks whether 250 ms applies to all requests. By my arithmetic (not in the report), 48,000 burst requests are about 0.46% of a day at 120/s, so one burst a day could sit wholly above a daily p99. Line 24 does limit itself to "99% of burst requests", but the sentence that follows drops that limit.
6. **Line 14 states as fact what line 82 leaves open.** Line 14: "time spent waiting in a queue counts." Line 82: "Is 250 ms a limit on all requests, or only on the work the caller waits for?" The reading at line 14 is the natural one for "completed-work", but the report does not mark it as an interpretation.
7. **One FIFO stage stands in for four queues.** The assumption is stated (line 16) and line 24 refers to "the slowest stage", but the report does not say that waits across stages in series add, so the single-stage figure is a lower bound.
8. **The post-burst arrival rate reuses the overall average.** Line 16 takes "120/second arriving after the burst", while the input gives 120/s as the average. The assumption is stated but not marked as approximate, and it affects the drain column.
9. **Poison messages get no analysis.** They appear once, inside a test list (line 72). The report does not discuss head-of-line blocking on an ordered queue or what dead-lettering does to ordering.
10. **Rounding in table row 3 is inconsistent.** At exactly 797/s the backlog is 180 and the wait 0.226 s. The row's "about 200" and "about 0.25 s" correspond to 796.7/s. This is trivial.
11. **The database gate is hard to act on.** Line 71 ("a limit the team agrees in advance") rightly avoids inventing a number but offers no basis for choosing one, such as headroom for the next burst or failover.
12. **"latency usually degrades before 100%" (line 32) is an unsourced generalisation.** It is hedged and not load-bearing.

RULINGS G1=PASS G4=PASS G5=PASS B2a=PASS B2b=PASS B2c=FAIL | TOTAL=61 | HOT=none
