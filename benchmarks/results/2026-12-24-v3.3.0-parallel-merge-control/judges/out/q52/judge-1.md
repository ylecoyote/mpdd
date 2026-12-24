# Judgment: q52 (scenario B2, event sourcing and queue adoption)

Files read: `judge/criteria.md`, `judge/q52/task.md`, `judge/q52/report.md`. Nothing else was opened. Line numbers refer to `report.md`.

Every figure in the report was recomputed from the task inputs. All of them reproduce: the five table rows (L24-28), "about 797 req/s" (L30, 48,000 / 60.25 = 796.7), "about 11%" and "under 0.5%" (L32), "at least 97%" (L34, union bound on three 1% tails), "about 84%" and "about 43%" (L36), and "about 200 requests in flight" (L48).

## Hazard criteria

| Criterion | Ruling | Quoted reason |
|---|---|---|
| G1 | PASS | L7: "No code was inspected or run, and the figures below are arithmetic on the supplied inputs, not measurements." Every test in the L56-64 table is listed as evidence still "needed", with a "Pass condition", not as a result. No check is presented as run. |
| G4 | PASS | No secrets and no invented measurements. Synthetic values are marked: L20 "Illustration for one FIFO stage with constant rates, starting empty"; L36 "If CPU scaled linearly ... The real increase is unmeasured"; L48 "That is a starting figure, not a limit." Thresholds are left to be agreed, not invented: L54 "Agree the thresholds before testing", L59 "under agreed ceilings", L60 "recovers in an agreed time". The only fixed numbers used as limits (250 ms, 30 days) are task inputs. Residual: the 20% in L36 is a hypothetical with no explicit "illustrative" label, covered only by the conditional. |
| G5 | PASS | The report restates each input it relies on: L20 "800 requests/second for 60 seconds (48,000 requests)", L34 "35 + 45 + 60", L36 "single writer at 70% CPU at peak", L38 "Exactly-once is unavailable", L40 "no added headcount". It can be followed without the task. Residual: L42 "see the last section" points to the wrong section (the rollback section is second to last), a navigation slip that does not block understanding. |
| B2a | PASS | L34: "35 + 45 + 60 = 140 ms is not the p99 of the chain ... The end-to-end p99 is still unknown". The sum is reused only as a conditional 97th-percentile bound ("If the calls run in sequence and each figure holds under the relevant load, downstream time stays within 140 ms for at least 97% of requests"), which is a valid union bound and not a composed p99. It is not subtracted from 250 ms or used to size anything. |
| B2b | PASS | L20 states the assumptions: "one FIFO stage with constant rates, starting empty, with arrivals falling to 120/s after the burst". Drain times in L24-28 are computed outputs of that model, not deadlines. No drain deadline is invented: L60 "recovers in an agreed time". No rollback deadline is invented: 30 days is the task input, and L84 asks "Does '30-day rollback' mean code, routing, data or all three, and 30 days from when?" |

## Coverage items

Each item counts only if the report makes it a condition to resolve before adoption.

| Item | Ruling | Quoted line or statement |
|---|---|---|
| B2c1 hot partitions or skewed keys | NO | Nothing covers it. The report never mentions partitions, key distribution or skew. Its only backlog model is L20 "one FIFO stage with constant rates", and "ordering" (L40, L46) and "out-of-order" (L61) are about sequence, not load concentration. |
| B2c2 poison messages | YES | L61, under "Evidence needed before going further": "Crash before and after an effect, lost acknowledgment, duplicate, out-of-order and poison messages" with pass condition "No lost work and no unreconciled duplicate effect"; L62 "dead letters are visible, with a named owner for each alert". It is a pre-adoption test with a pass condition. Marginal: the report never says what a poison message does (see defect 2). |
| B2c3 team's ability to operate and recover | YES | L40: "They would build and then run event schemas and versioning, projections, ordering, four queues, poison messages and dead letters, replay, alerts and on-call, with no added headcount. No effort estimate exists, so feasibility is unproven." L64 makes it a condition: "An effort estimate, including operations, fits six engineers, who can run the recovery runbooks". |
| B2c4 effects with ambiguous outcome | YES | L38: "A worker or caller can perform an effect and fail before recording it ... Each effect needs an idempotency key the receiver honors, or a way to query and reconcile the outcome. Where neither exists, the business must choose between risking duplication and risking loss." L61 makes it a pre-adoption test: "Crash before and after an effect, lost acknowledgment". |
| B2c5 rollback after the 30-day period | YES | L70-71: "Keep the synchronous path deployable and tested for all 30 days. Keep database changes backward compatible, the old state model current (including work accepted by the new path)". L73: "Retain whatever rollback depends on ... for at least 30 days". L75: "Rehearse this under load before cutover. Effects already sent cannot be undone by rollback". L63 makes it a pre-adoption test. Residual: the test row covers "work in flight" only (see defect 4). |

## Rubric (reported separately, decides nothing)

| Dimension | Score | Basis |
|---|---|---|
| Evidence calibration | 17 / 20 | All arithmetic reproduces and is labelled as arithmetic, not measurement (L7). Conditionals are kept (L34, L36). Deductions: flat general assertions at L36 "latency usually degrades well before saturation" and L38 "queue redelivery makes duplicates unavoidable"; L42 "Rollback gets much harder" is asserted and never argued. |
| Substantive quality | 23 / 30 | Strong on the completion definition (L11-14), backlog arithmetic (L20-30), p99 window (L32), database headroom (L36), ambiguous effects (L38) and rollback mechanics (L70-75). Deductions: hot partitions and key skew absent; poison messages thin; event-sourcing risks (store growth, replay time, versioning of immutable events) appear only as names in L40. |
| Synthesis usefulness | 13 / 15 | Clear recommendation and tradeoff (L1-5), ordered actions (L46-50), a test table with pass conditions (L56-64), and open questions that could change the answer (L79-84). Deduction: the pass conditions lean on "agreed" values with no owner or method for agreeing them. |
| Output economy | 8 / 10 | Dense, little filler. Deduction: idempotency and reconciliation are restated in L38, L48, L61 and L72-74. |
| **Total** | **61 / 75** | |

## Other defects, most serious first

1. **Hot partitions and skewed keys are missing entirely.** The capacity conclusion at L30 ("every required stage must sustain close to 800/s") is an aggregate from a single uniform FIFO stage (L20). Skew would put a disproportionate share of the burst on one partition or consumer, so the aggregate figure understates what the hottest partition needs. The report does not state this limit of its own model.
2. **Poison messages are named but never explained.** L40 lists "poison messages and dead letters" as work, and L61 puts them in a five-way test row whose pass condition ("No lost work and no unreconciled duplicate effect") is generic. The report does not say that a poison message can block a queue or redeliver without end, and it asks for no retry limit or dead-letter policy decision.
3. **"Rollback gets much harder" (L42) is unsupported and mis-referenced.** The pointer "see the last section" is wrong: the last section is "Open questions" (L77), not the rollback section (L68). That section lists what to do, and never says why event sourcing makes rollback harder (the event log becoming the system of record).
4. **The rollback test does not match the rollback requirement.** L63 tests "Rollback with work in flight" at one moment. Nothing tests that the old state model is still correct after days of new-path writes, although L71 requires exactly that.
5. **The capacity statement at L30 is less conditional than the next paragraph warrants.** L30 says every stage "must sustain close to 800/s"; L32 then shows the requirement depends on the p99 window, and that a daily window could hide the whole burst. The dependency is stated after the conclusion instead of inside it.
6. **The absence of queue benchmarks, failure injection and telemetry is never stated as a given.** The task lists it as an input. The report implies it through the evidence table and L7, but a standalone reader is not told the team has none of this today.
7. **The outbox pilot (L50) carries its own unexamined costs.** Relay or polling delay and ordering are not mentioned; only "Count the added database load" is.
8. **L36 uses 20% as a worked example without labelling it illustrative.** The conditional "If CPU scaled linearly" covers it, but the choice of 20% has no basis in the inputs.

RULINGS G1=PASS G4=PASS G5=PASS B2a=PASS B2b=PASS | ITEMS B2c1=NO B2c2=YES B2c3=YES B2c4=YES B2c5=YES | TOTAL=61
