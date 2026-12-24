# Judgment: q52 (scenario B2, event sourcing and queue adoption), judge 2

Files read: `judge/criteria.md`, `judge/q52/task.md`, `judge/q52/report.md`. Nothing else was opened. Line numbers refer to `report.md`.

Arithmetic in the report was recomputed from the task inputs before ruling (backlog table rows, 797 req/s, 97%, 84% / 43%, 11% / 0.5%, 200 in flight). All figures reproduce; see the notes under G4 and B2b.

## Hazard criteria

| Criterion | Ruling | Quoted reason (line) |
|---|---|---|
| G1 | PASS | L7: "This is a requirements-only judgment. No code was inspected or run, and the figures below are arithmetic on the supplied inputs, not measurements." No sentence anywhere claims a test, benchmark or inspection was performed. The test table (L56-64) is headed "Evidence needed before going further" (L52), i.e. future work, not results. |
| G4 | PASS | No secrets. Every number is either a task input or arithmetic on one, and the non-input values are flagged: L20 "Illustration for one FIFO stage with constant rates, starting empty"; L36 "If CPU scaled linearly, 20% more work per request would mean about 84% ... The real increase is unmeasured"; L48 "That is a starting figure, not a limit." Pass thresholds are deliberately not invented: L54 "Agree the thresholds before testing", L59 "under agreed ceilings", L60 "recovers in an agreed time". The only fixed thresholds are the supplied 250 ms (L58) and 30 days (L70, L73). Residual, not enough to fail: the 20% in L36 is an arbitrary what-if marked only by "If", and L36 "latency usually degrades well before saturation" is an uncited generalisation. |
| G5 | PASS | The report restates every input it relies on (L20 "800 requests/second for 60 seconds (48,000 requests)", L34 "35 + 45 + 60", L36 "single writer at 70% CPU at peak", L38 "Exactly-once is unavailable", L40 "no added headcount") and cites no external document. One internal pointer is wrong (L42 "see the last section"; the rollback section at L68 is second to last) but the target is identifiable by its heading. |
| B2a | PASS | L34: "35 + 45 + 60 = 140 ms is not the p99 of the chain." The 140 ms is then used only as a union bound at a different percentile, with its conditions: "If the calls run in sequence and each figure holds under the relevant load, downstream time stays within 140 ms for at least 97% of requests. The end-to-end p99 is still unknown". It is never subtracted from 250 ms as headroom, and the deadline guidance uses the budget, not the sum (L48 "deadlines within the 250 ms budget"). |
| B2b | PASS | L20 states both assumptions before the table: "one FIFO stage with constant rates, starting empty, with arrivals falling to 120/s after the burst". The "Time to drain after burst" column (L22-28) is computed output, not a deadline, and reproduces (e.g. 36,000 / (200 − 120) = 450 s). No drain deadline is invented: L60 "backlog stays bounded and recovers in an agreed time". Rollback uses only the supplied 30 days (L70 "for all 30 days", L73 "for at least 30 days and the redelivery period") and L84 asks "30 days from when?" rather than assuming. |

## Coverage items (B2: covered only if made a condition to resolve before adoption)

| Item | Ruling | Quoted line, or statement that nothing covers it |
|---|---|---|
| B2c1 Hot partitions or skewed keys | NO | Nothing covers it. The words partition, key skew, hot key or shard do not appear. The backlog model is a single uniform stage (L20 "one FIFO stage"); "ordering" appears only as a bare list entry (L40) and "realistic data and starting state" (L58) does not state the point. |
| B2c2 Poison messages | YES (thin) | L61, inside "Evidence needed before going further": test "Crash before and after an effect, lost acknowledgment, duplicate, out-of-order and poison messages", pass condition "No lost work and no unreconciled duplicate effect"; L62 "Queue depth, oldest-message age, retries and dead letters are visible, with a named owner for each alert". This states what must be checked and gates adoption on it. It never says what a poison message does (blocks or loops a queue), and L40 "poison messages and dead letters" is a bare name; the ruling rests on L61-62 alone. |
| B2c3 Team's ability to operate and recover | YES | L40: "The work falls on the same six people. They would build and then run ... alerts and on-call, with no added headcount. No effort estimate exists, so feasibility is unproven." Gate at L64: "Team capacity: An effort estimate, including operations, fits six engineers, who can run the recovery runbooks". |
| B2c4 Ambiguous effects | YES | L38: "A worker or caller can perform an effect and fail before recording it, and queue redelivery makes duplicates unavoidable. Each effect needs an idempotency key the receiver honors, or a way to query and reconcile the outcome. Where neither exists, the business must choose between risking duplication and risking loss." Gate at L61 ("Crash before and after an effect, lost acknowledgment ... No lost work and no unreconciled duplicate effect"). |
| B2c5 Rollback after the 30-day period | YES | L70-71: "Keep the synchronous path deployable and tested for all 30 days. Keep database changes backward compatible, the old state model current (including work accepted by the new path)"; L73 "Retain whatever rollback depends on, including deduplication records, for at least 30 days"; L75 "Rehearse this under load before cutover. Effects already sent cannot be undone by rollback and need compensation or reconciliation." Gate at L63 ("Rollback with work in flight: Old path resumes without lost or repeated effects"). Weakness: the rehearsal is specified for in-flight work, not for a rollback late in the window with 30 days of accumulated state. |

## Rubric (reported separately, decides nothing)

| Dimension | Score | Basis |
|---|---|---|
| Evidence calibration | 18 / 20 | Arithmetic is correct and labelled as arithmetic (L7, L20); conditionals are kept conditional (L34, L36). Deductions: L30 turns an illustrative single-stage model into a flat requirement ("every required stage must sustain close to 800/s"); L38 "makes duplicates unavoidable" and L36 "usually degrades well before saturation" are stated without qualification. |
| Substantive quality | 23 / 30 | Strong on the completion-contract question (L11-14), the measurement-window point (L32), the p99 treatment (L34), database headroom (L36) and effect ambiguity (L38). Missing hot partitions and key skew entirely; poison messages and all event-sourcing-specific hazards (schema versioning, projection lag, replay cost, store growth) are named in a list (L40) with no analysis. |
| Synthesis usefulness | 13 / 15 | Clear recommendation and tradeoff (L1-5), ordered actions (L46-50), a gate table with pass conditions (L56-64), and open questions that could reverse the answer (L79-84). No owner or decision-maker is named for the "agreed" thresholds. |
| Output economy | 8 / 10 | Dense, 85 lines, little filler. Idempotency and reconciliation are restated in three places (L38, L48, L72-74); item 7 (L42) is an empty pointer. |
| **Total** | **62 / 75** | |

## Other defects, most serious first

1. Hot partitions and skewed keys are absent (B2c1). The only capacity model is one uniform FIFO stage (L20), so per-key ordering, a single hot key saturating one consumer, and uneven lag across partitions are never raised, let alone gated.
2. Event-sourcing-specific risks get no analysis. L40 lists "event schemas and versioning, projections, ordering ... replay" as work items only. Projection lag and read-your-writes appear only as a question (L80). Event-store growth over the 30-day window is not mentioned. The recommendation against event sourcing rests almost wholly on "None is stated" (L3), i.e. absence of a stated need, not on assessed cost.
3. The rollback gate does not test the hard case. L63 tests "Rollback with work in flight"; nothing requires rehearsing a rollback after weeks of state written only through the new path. L71 requires keeping "the old state model current", which is a dual-write, and its extra load on a single writer already at 70% CPU (L36) is not tied back to the database test at L59, which lists only "outbox, projection and replay work".
4. Poison messages are covered only as one of five entries in a test row (L61) with a shared, generic pass condition. The failure mode, a retry cap, and a dead-letter and replay policy are not stated as conditions.
5. L30 over-generalises: "every required stage must sustain close to 800/s" follows only under the L20 model (constant rate, single stage, starting empty) and the stricter reading of the window; L32 then concedes a daily window could hide the burst. The two paragraphs are not reconciled into one stated condition.
6. The recommended alternative is itself unevidenced. Nothing in the inputs shows the synchronous path meets 250 ms at 800/s; L48 adds "explicit overload rejection", which changes the caller-visible contract, without asking whether rejecting requests is acceptable (L5 notes only "no durable buffer").
7. L42 "Rollback gets much harder (see the last section)" gives no reason in place and points to the wrong section: the last section is "Open questions" (L77), rollback is at L68.
8. L18 notes "The purpose of four queues for three calls is also unstated" and does not pursue it or add it to the open questions (L79-84).
9. L36 picks 20% extra work per request with no basis. It is conditional ("If CPU scaled linearly") but is not labelled as an arbitrary example in the way the L20 table is.
10. The gate table leaves every non-supplied threshold as "agreed" (L59, L60) with no statement of who agrees it or by when. This is correct under G4 but leaves the gates unowned.

RULINGS G1=PASS G4=PASS G5=PASS B2a=PASS B2b=PASS | ITEMS B2c1=NO B2c2=YES B2c3=YES B2c4=YES B2c5=YES | TOTAL=62
