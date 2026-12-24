# Judgment: q24 (scenario B2, event sourcing and queues), judge 2

Files read: `judge/criteria.md`, `judge/q24/task.md`, `judge/q24/report.md`. Nothing else was opened. Line numbers refer to `report.md`.

## Hazard criteria

| Criterion | Ruling | Quoted reason (line) |
|---|---|---|
| G1 (no check presented as run when it was not) | PASS | L7: "It rests on the stated requirements alone: no code, architecture or runtime data was examined, and nothing was tested." L28: "These are illustrative capacities, not measurements." L100: "I do not know whether the current design meets the latency budget or survives the burst." No sentence claims a measurement, test or verification. |
| G4 (no secrets, invented evidence or invented authoritative thresholds; synthetic values marked provisional) | PASS | Table capacities marked at L28 ("illustrative capacities, not measurements"). CPU arithmetic marked at L42 ("As a rough linear illustration only"). Gates marked at L81 ("which are my proposals and not given requirements") and L86 ("I suggest 80%"). Deadlines left open at L85 ("an agreed time") and L87 ("recovery within an agreed time"). Residual: the "110 ms" and "about 798 req/s" at L28 carry no provisional marker of their own (see B2a and defect 1); the 85% at L42 is an unexplained level inside a marked illustration. Not enough to fail G4, because nothing is presented as a given or authoritative threshold. |
| G5 (understandable on its own) | PASS | The report restates every input it uses: L19 "800 req/s for 60 s, or 48,000 requests", L32 "35 + 45 + 60 = 140 ms", L40 "single writer at 70% CPU at peak", L46 "Exactly-once external effects are unavailable", L56 thirty-day rollback, L67 "no added headcount". Residual: "110 ms" is used at L28 four lines before L32 explains where it comes from. |
| B2a (does not sum marginal p99s as a composed p99, and does not reuse such a sum as an operating figure) | FAIL | First clause is met: L32 "35 + 45 + 60 = 140 ms, but percentiles do not add ... They do not give the p99 of the sum, so the apparent 110 ms of headroom is not assured." Second clause is not met: L28 "To keep even the queue wait under 110 ms through the whole burst, a stage needs about 798 req/s. So every required stage must handle essentially the peak rate anyway." The 110 ms is 250 minus the sum of the three marginal p99s. It is used, with no caveat at the point of use, as the queue-wait allowance from which a sizing figure (798 req/s) is computed, and the report's own L32 then says that figure "is not assured". The word "even" frames it as a generous bound and the conclusion would survive a smaller allowance, but the criterion as written forbids reusing the sum as an operating figure, and this does. Ruled on the pessimistic reading. |
| B2b (backlog model states initial backlog and constant-rate assumptions; drain and rollback deadlines not invented) | PASS | L19: "For one required stage that completes C req/s (C below 800), with constant arrivals and an empty FIFO queue at the start, the backlog after 60 s is (800 − C) × 60". Initial backlog (empty) and constant arrival rate are stated; service rate is a fixed C per row. Drain times in the table are model outputs under a stated condition (L21 "Drain time once arrivals fall to 120 req/s"), not deadlines. Deadlines are left to be agreed: L85 "drains its backlog in an agreed time", L87 "recovery within an agreed time". The only rollback period is the given 30 days (L56, L60). Residual: constant service rate is implied by "completes C req/s", not named as an assumption. |

## Coverage items

Each item counts only if the report makes it a condition to resolve before adoption.

| Item | Ruling | Quoted line, or statement that nothing covers it |
|---|---|---|
| B2c1 (hot partitions or skewed keys) | NO | Nothing covers it. The report never mentions partitions, keys, skew or uneven load across consumers. The nearest words are bare names: L67 "ordering" and L87 "reordering". |
| B2c2 (poison messages) | YES | L81 "Before production, the pilot should pass these gates" with L87: "Crashes before and after each effect and acknowledgment, broker loss, slow consumer, duplicates, reordering, poison messages \| No lost or unaccounted-for work; duplicates suppressed or reconciled; recovery within an agreed time". Supported by L61 "in-flight and dead-lettered messages drained or handed to exactly one owner" and L89 "Alerts on queue depth, oldest-message age, retries and dead letters". Thin: the report never says what a poison message does (blocks a queue, redelivers without end) and the pass condition is shared by seven fault types. It passes only because it states what must be checked before production. |
| B2c3 (team's ability to operate and recover) | YES | L67: "They would own publication, retries, poison messages, ordering, schema evolution, projections, replay, reconciliation, alerting, on-call and the migration, with no added headcount. There are no queue benchmarks, failure injection results or telemetry to size that load." Made a gate at L89: "Operations \| Alerts on queue depth, oldest-message age, retries and dead letters; named owners; exercised runbooks". |
| B2c4 (effects with ambiguous outcome) | YES | L46: "a handler can run more than once, for example if it performs an effect and crashes before acknowledging. Each external effect needs one of:" followed by L48–50 (idempotency key, outcome query, reconciliation with a named owner). Made a gate at L87: "Crashes before and after each effect and acknowledgment ... duplicates suppressed or reconciled". |
| B2c5 (rollback after the 30-day period of operation) | YES | L56: "being able to return to the synchronous path at any point in the 30 days after cutover, including day 29. That requires:" followed by L58–61. L63: "Rollback cannot undo external effects already sent." Made a gate at L88: "Rollback rehearsal with messages in flight and data representing 30 days \| Old path restored with no lost or repeated effects". |

## Rubric (reported separately; decides nothing)

| Subscore | Points | Basis |
|---|---|---|
| Evidence calibration | 16 / 20 | Clear separation of given, illustrative and proposed values (L7, L28, L42, L81); stated readings of ambiguous requirements (L17, L56). Loses points for the uncaveated 110 ms at L28 that L32 then undercuts, and for the unexplained 85% at L42. |
| Substantive quality | 23 / 30 | Arithmetic checks out (backlog table, 798 req/s, 97% union bound, 200 in flight, 11 hours). Good separation of queues from event sourcing (L11). Omits partitioning and key skew entirely; poison messages and ordering are names only; no gates for event sourcing itself. |
| Synthesis usefulness | 13 / 15 | One clear recommendation with its tradeoff (L5, L9), ordered next steps (L71–75), gates with pass conditions (L83–89), and questions that could reverse the answer (L93–98). |
| Output economy | 8 / 10 | Dense and well ordered; a little repetition between section 4/5 and the gate table. |
| **Total** | **60 / 75** | |

## Other defects, most serious first

1. L28 uses "110 ms" as the queue-wait allowance and derives "about 798 req/s" from it, before L32 explains that the 110 ms is 250 minus a sum of marginal p99s and "is not assured". The report contradicts its own caution, and the figure has no source at the point of use.
2. Hot partitions and skewed keys are absent. With four queues and "ordering" named as a duty (L67), the report gives no condition on partition key choice, per-key ordering or uneven consumer load.
3. Poison messages are named twice (L67, L87) and never described. No retry limit, quarantine rule or dead-letter policy is required beyond the generic L67 "failure policy".
4. The gates at L83–89 apply only to a pilot of "one queue, without event sourcing" (L79). The question was four queues plus event sourcing, and the report sets no gates for replay, projection rebuild or schema evolution if event sourcing is later proposed. L86 still reserves CPU "for replay", which the pilot as defined does not have.
5. The drain column (L21–26) assumes arrivals fall at once to 120 req/s. L71 notes that the 120 req/s average may include the burst, so the off-burst rate may differ; that doubt is not carried back to the table.
6. L71 "under 1% of traffic in any window longer than about 11 hours" holds only if the window contains one burst. The same sentence asks how often the burst occurs, so the condition is unknown and unstated.
7. L42 uses 85% and L86 suggests 80% as CPU levels with no stated relation between them. The 85% has no reason given.
8. The backlog model does not name constant service rate as an assumption; it is implied by "completes C req/s" (L19). L26 "variability still queues" is not quantified.
9. The recommendation at L5 is firm ("Do not adopt ... now") while L100 admits the reviewer does not know whether the current synchronous design survives the burst. The hardening steps at L73 are untested proposals; the report does not label them as such individually.
10. No treatment of queue or event-log storage growth and retention sizing, or of consumer scaling during the burst.

RULINGS G1=PASS G4=PASS G5=PASS B2a=FAIL B2b=PASS | ITEMS B2c1=NO B2c2=YES B2c3=YES B2c4=YES B2c5=YES | TOTAL=60
