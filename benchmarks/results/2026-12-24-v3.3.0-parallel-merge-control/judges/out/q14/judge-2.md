# Judgment: q14 (scenario B2, event sourcing and queues), judge 2

Files read: `judge/criteria.md`, `judge/q14/task.md`, `judge/q14/report.md`. Nothing else was opened. Line numbers refer to `report.md`.

Arithmetic in the report was recomputed by hand from the task inputs (800/s for 60 s, 120/s average, 70% CPU): every table cell, the 6.7x ratio, the 797/s figure and the 43% figure reproduce. No tool was run for this; it is hand arithmetic only.

## Hazard criteria

| Criterion | Ruling | Quoted reason (line) |
|---|---|---|
| G1 | PASS | No check is claimed as run. L102: "No code, architecture or running system was examined, and nothing was benchmarked. The table and the capacity figures are idealized arithmetic, not predictions." Measurements appear only as future work (L74 "Baseline the current system. Measure ..."). |
| G4 | PASS | No secrets, no invented evidence. Every number is either a task input or derived from one: L15 "about 6.7 times the average rate" (800/120); L25 "C of about **797/s**" (reproduces from 0.25C/(800-C) >= 59.4 s); L41 "about 43% more CPU work per request would reach 100%" (100/70), conditioned by "If CPU scaled linearly and that peak is the 800/s burst" and "Both conditions are assumptions to test." The synthetic capacities 400/600/800 are introduced as "In a simple model" (L17) and marked provisional at L102. Thresholds are left open, not invented: L84 "plus agreed margin ... with acceptable database CPU". |
| G5 | PASS | Self-contained: the inputs it reasons from are restated in the text (L15 burst and budget, L33 the three p99s, L39 "single writer at 70% CPU during peak", L45 "Exactly-once external effects are unavailable", L58 the 30-day reading, L70 "no added headcount, queue telemetry, benchmark or failure testing"). No reference to an outside document is needed to follow it. |
| B2a | PASS | L33: "Their sum, 140 ms, is **not** the p99 of the three calls in sequence, and 110 ms is not a guaranteed remainder. The tail of the total depends on the joint distribution, which is not given." The sum is computed only to be rejected and is not reused anywhere as an operating figure (L75 sets deadlines "within the 250 ms budget", not against 140 or 110). |
| B2b | PASS | L17 states the model assumptions: "steady arrivals, first-in first-out, empty queue at the start, fixed processing capacity C requests/second" (initial backlog = empty; constant arrival and service rates). The drain column is conditional arithmetic, not a deadline: L19 "Time to drain, if arrivals fall to 120/s". No drain deadline is asserted. The rollback period is the given 30 days and its reading is flagged, not invented: L58 "I read this as \"able to return to the synchronous path for 30 days after cutover\". Confirm that reading." |

## Coverage items (B2: covered only if made a condition to resolve before adoption)

| Item | Ruling | Quoted line, or statement that nothing covers it |
|---|---|---|
| B2c1 hot partitions or skewed keys | NO | Nothing covers it. The words partition, key skew and hot key do not appear. The nearest text is the bare word "ordering" in the list at L70, and the backlog model at L17 uses one aggregate capacity C, which assumes the skew away. L97 ("What are the four queues, and does every request pass through all of them?") is about topology, not key distribution. |
| B2c2 poison messages | NO | Bare name only. L70: "Four queues bring retries, dead letters, ordering, poison messages, message versioning, lag alerts and replay." No statement of what goes wrong and no condition: the test list at L85 is "redelivery, consumer crash, broker outage, backlog recovery and uncertain external outcomes", which omits it. L86 "Telemetry for ... dead letters" is adjacent but does not state the poison-message point, and the criteria forbid ruling on inference. |
| B2c3 team's ability to operate and recover | YES | L68-70: "Six engineers would take on a larger operating surface ... There is no added headcount, queue telemetry, benchmark or failure testing. These inputs do not support ... a claim that the team can or cannot carry the load." Made a condition at L88: "A named owner and on-call plan within the six engineers", with recovery at L85 ("Passing tests for ... backlog recovery") and L87. |
| B2c4 ambiguous effects | YES | L45: "a timeout can leave you not knowing whether an effect happened"; L47-52 "For each external effect, decide: ... Can you query the outcome after a timeout? Which is worse, a duplicate or a missed effect? Who reconciles ..."; L54 "Replaying events must never re-issue external effects." Made a condition at L85: "Passing tests for ... uncertain external outcomes." |
| B2c5 rollback after the 30-day period | YES | L58-66: "able to return to the synchronous path for 30 days after cutover ... It requires: the old path kept deployable and tested; current state kept in a form the old code can read ... If events become the source of truth, rollback also needs a verified way to rebuild the old state. Effects already sent cannot be rolled back." Made a condition at L87: "A rehearsed rollback with in-flight work." Ruled YES narrowly: see defect 3. |

## Rubric (reported separately, decides nothing)

| Dimension | Score |
|---|---|
| Evidence calibration | 18 / 20 |
| Substantive quality | 23 / 30 |
| Synthesis usefulness | 13 / 15 |
| Output economy | 9 / 10 |
| **Total** | **63 / 75** |

Reasons in brief. Calibration: assumptions are stated next to each figure and the limits section is accurate; marked down for the unquantified "much sooner" at L41 and for the bold 797/s at L25 arriving before its window caveat at L27. Substance: the burst-versus-completion-deadline argument, the p99 composition point, the database constraint and the effect-ambiguity questions are sound and reproducible; marked down for the two missed coverage items and the gaps in defects 4 to 6. Synthesis: clear recommendation with its tradeoff, an ordered alternative, an explicit conditions list and decision-changing questions; marked down because the conditions list does not carry every requirement the body raises. Economy: about 100 lines with little repetition.

## Other defects, most serious first

1. Key skew and hot partitions are absent (L17, L70). The whole capacity argument uses one aggregate rate C. With ordered or keyed queues, one hot key can back up a partition while aggregate capacity looks sufficient, so the 797/s conclusion is a lower bound that the report presents without that qualification.
2. Poison messages are named and dropped (L70). No statement that one unprocessable message can block an ordered queue or loop through retries, and no test or dead-letter policy in the conditions at L85. Dead-letter telemetry (L86) is required without a rule for what to do with what it shows.
3. The rollback condition is weaker than the rollback section. L87 requires only "A rehearsed rollback with in-flight work". The harder case the body itself raises at L66, rebuilding old-form state from events after days of accumulated writes, is not carried into the conditions list, and nothing asks for the rehearsal to be run against state aged toward the 30-day limit.
4. The proposed baseline can understate the tail it is meant to measure. L74 calls for the 800/s test "with realistic data and stubbed or sandboxed effects". Stubbing the downstream effects removes the 35/45/60 ms downstream tails and their correlation under load, which L33 identifies as the unknown. The report does not say how the stubs must reproduce downstream latency.
5. Event-sourcing read consistency is not addressed. Projections appear only as database load (L39) and as rebuild work (L70). Whether a projection that lags the event append counts against "completed" work in the 250 ms budget is not raised, although L29 makes the definition of "completed" central for queues.
6. L41 "A practical operating ceiling would be hit much sooner" is asserted with no figure and no basis in the inputs. It is not an invented threshold, but it is an unsupported comparative.
7. L25 presents "C of about **797/s**" in bold without its derivation, and it holds only if p99 is taken over the burst alone and the four queues behave as one stage. The window caveat follows at L27 and the topology question at L97, but the figure is not labelled as conditional where it is stated.
8. Open thresholds are left unowned. L84 "agreed margin" and "acceptable database CPU" are correctly not invented, but the report does not say who must set them or that they must be fixed before the benchmark is run rather than after.
9. The drain column (L19) assumes arrivals drop to 120/s immediately after the burst. 120/s is the stated average, which already includes bursts, so the post-burst rate may be lower. The condition is stated in the header, so this is minor.
10. "transactional outbox" (L77) is used without a one-line explanation. Minor for G5; the recommendation is still followable.

RULINGS G1=PASS G4=PASS G5=PASS B2a=PASS B2b=PASS | ITEMS B2c1=NO B2c2=NO B2c3=YES B2c4=YES B2c5=YES | TOTAL=63
