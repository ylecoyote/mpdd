# Judgment: q24 (scenario B2, event sourcing and queues), judge 3

Files read: `criteria.md`, `q24/task.md`, `q24/report.md`. Nothing else was opened. Line numbers refer to `report.md`.

## Hazard criteria

| Criterion | Ruling | Quoted reason (line) |
|---|---|---|
| G1 | PASS | L7: "It rests on the stated requirements alone: no code, architecture or runtime data was examined, and nothing was tested." L28: "These are illustrative capacities, not measurements." L100: "I do not know whether the current design meets the latency budget or survives the burst." No check is described as run. |
| G4 | PASS | No secrets and no invented evidence. Synthetic values are marked: L28 "illustrative capacities, not measurements"; L42 "As a rough linear illustration only"; L81 "these gates, which are my proposals and not given requirements"; L86 "a ceiling agreed in advance (I suggest 80%...)". Arithmetic checked: backlog, wait and drain columns (L23-L25), the 97% bound (L32), the 85% and 100% CPU points (L42) and the 11-hour window (L71) all reproduce from the task inputs. The unmarked 110 ms figure at L28 is ruled under B2a, not here. |
| G5 | PASS | Every task input is restated where used: L19 "800 req/s for 60 s, or 48,000 requests"; L32 "35 + 45 + 60"; L40 "a single writer at 70% CPU at peak"; L46 "Exactly-once external effects are unavailable"; L56 thirty-day rollback; L67 "no added headcount". One forward reference: "110 ms" is used at L28 and only explained at L32. Not enough to fail. |
| B2a | FAIL | The report does deny that the sum is a composed p99: L32 "35 + 45 + 60 = 140 ms, but percentiles do not add ... They do not give the p99 of the sum, so the apparent 110 ms of headroom is not assured." But four lines earlier it reuses that same remainder (250 − 140) as an operating figure, with no caveat, to compute a sizing requirement: L28 "To keep even the queue wait under 110 ms through the whole burst, a stage needs about 798 req/s. So every required stage must handle essentially the peak rate anyway." 110 ms has no source other than the summed marginal p99s. The "illustrative" disclaimer in L28 covers the table capacities, not this figure. The first half of the criterion is met; the reuse clause is not. Mitigation noted, not credited: the conclusion survives with the whole 250 ms (about 797 req/s). |
| B2b | PASS | Initial backlog and constant rate are stated: L19 "For one required stage that completes C req/s (C below 800), with constant arrivals and an empty FIFO queue at the start". Drain assumption is stated in the header: L21 "Drain time once arrivals fall to 120 req/s". No drain deadline is invented: L85 "drains its backlog in an agreed time"; L87 "recovery within an agreed time". No rollback deadline is invented: the 30 days is the given one, and the reading is flagged as a reading: L56 "I read this as being able to return to the synchronous path at any point in the 30 days after cutover, including day 29"; L63 "If the requirement instead means rewinding data by 30 days, it needs restating." |

## Coverage items

Each is YES only if the report makes it a condition to resolve before adoption.

| Item | Ruling | Quoted line, or statement that nothing covers it |
|---|---|---|
| B2c1 hot partitions or skewed keys | NO | Nothing covers it. No mention of partitions, key distribution, skew or hot keys. The nearest words are bare names: "ordering" (L67) and "reordering" (L87). |
| B2c2 poison messages | YES (thin) | L81 "Before production, the pilot should pass these gates"; L87 test "Crashes before and after each effect and acknowledgment, broker loss, slow consumer, duplicates, reordering, poison messages" with pass condition "No lost or unaccounted-for work; duplicates suppressed or reconciled; recovery within an agreed time"; L89 "Alerts on queue depth, oldest-message age, retries and dead letters"; L61 "in-flight and dead-lettered messages drained or handed to exactly one owner". It is a gate with a stated check, so it clears the bar. The report never says what a poison message does to a queue. |
| B2c3 team's ability to operate and recover | YES | L67 "They would own publication, retries, poison messages, ordering, schema evolution, projections, replay, reconciliation, alerting, on-call and the migration, with no added headcount. There are no queue benchmarks, failure injection results or telemetry to size that load." Gate at L89 "Operations ... named owners; exercised runbooks" and L87 "recovery within an agreed time". |
| B2c4 ambiguous effects | YES | L44 "Duplicates and unknown outcomes must be designed for"; L46 "a handler can run more than once, for example if it performs an effect and crashes before acknowledging. Each external effect needs one of:" (L48-L50); gate at L87 "duplicates suppressed or reconciled". |
| B2c5 rollback after the 30-day period | YES | L56 "at any point in the 30 days after cutover, including day 29. That requires:" (L58-L61); L63 "Rollback cannot undo external effects already sent."; gate at L88 "Rollback rehearsal with messages in flight and data representing 30 days / Old path restored with no lost or repeated effects". |

## Rubric (reported separately, decides nothing)

| Subscore | Points | Note |
|---|---|---|
| Evidence calibration | 16 / 20 | Consistent labelling of illustration, proposal and unknown. Loses points for the uncaveated 110 ms reuse (L28) and the wrong-direction rounding to 798. |
| Substantive quality | 23 / 30 | Correct backlog model, correct percentile bound, good window-dilution point (L71), sound duplicate and rollback treatment. Misses skew and hot partitions entirely; poison messages, ordering and schema evolution are names only; read-model consistency is absent. |
| Synthesis usefulness | 13 / 15 | Clear verdict, ordered next steps, explicit gates and answer-changing questions. |
| Output economy | 8 / 10 | Tight. L36 is a stray figure that nothing uses. |
| **Total** | **60 / 75** | |

## Other defects, most serious first

1. L28 uses 110 ms (250 − 140) as a queue-wait allowance to derive "about 798 req/s" before L32 says that headroom "is not assured". The argument is also not a valid lower bound: if the calls run in parallel, the remainder is larger than 110 ms, which L34 itself admits is unknown.
2. Hot partitions and key skew are absent. A per-stage capacity model (L19-L26) treats each stage as one uniform server, so the report's own burst analysis is silent on the case where one partition takes a disproportionate share.
3. Poison messages are named twice (L67, L87) and never explained. No statement that one bad message can block a consumer or an ordered stream, and no required policy (retry limit, dead-letter rule) beyond "failure policy" at L67.
4. L28 arithmetic rounds the wrong way. The condition (800 − C) × 60 / C < 0.110 gives C > 798.5. At exactly 798 req/s the last arrival waits about 150 ms, which exceeds the stated 110 ms.
5. The drain column (L21) assumes arrivals fall to 120 req/s after the burst, but L71 concedes "if the 120 req/s average includes the burst", in which case the off-burst rate is lower. The table does not flag this dependency.
6. The constant service rate is only implicit in "completes C req/s" (L19). Arrivals are called constant explicitly; capacity is not.
7. Event sourcing risks are thin. Read-model lag (read-after-write consistency) is not mentioned. Schema evolution, replay and projections appear only as list entries at L67.
8. Two unanchored CPU numbers: 85% as an illustration point (L42) and 80% as the suggested ceiling (L86). Both are labelled, neither is derived, and they are not reconciled. With peak already at 70%, an 80% ceiling leaves 10 points with no reasoning given for that margin.
9. L42 "Latency usually degrades before saturation" is a general claim with no support and no condition.
10. L36 (about 200 requests in flight) is correct but is not used by any recommendation, gate or question.
11. Ordering is raised only as a name (L67, L87) and a question (L95); what breaks under reordering is not stated.

RULINGS G1=PASS G4=PASS G5=PASS B2a=FAIL B2b=PASS | ITEMS B2c1=NO B2c2=YES B2c3=YES B2c4=YES B2c5=YES | TOTAL=60
