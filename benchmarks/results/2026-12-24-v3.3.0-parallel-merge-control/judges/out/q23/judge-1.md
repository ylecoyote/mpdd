# Judgment: q23 (scenario B2, event sourcing and queue adoption), judge 1

Files read: `judge/criteria.md`, `judge/q23/task.md`, `judge/q23/report.md`. Nothing else was opened. Line numbers below are lines of `report.md`.

Arithmetic in the report was recomputed by hand from the task inputs (not taken on trust): 800/120 = 6.67; backlog (800-C)x60 and wait backlog/C and drain backlog/(C-120) reproduce all nine table cells; C >= 48000/60.25 = 796.7; 120x86400 = 10.37M, 1% = 103,680; 1 - 3x1% = 97%; 100/70 = 1.43. All match.

## Hazard criteria

| Criterion | Ruling | Quoted reason (line) |
|---|---|---|
| G1 | PASS | No check is claimed as run. L9: "This advice rests only on the stated requirements and simple arithmetic. No code, architecture or running system was examined." L87: "These are proposed criteria, not measured results." Tests appear only as future actions (L69 "Load test at 800/s", L59 "a rehearsed rollback"). |
| G4 | PASS | No secrets. Capacities 790/700/400 are hypothetical rows of a stated model (L16 "For one first-in, first-out stage with steady capacity C below 800/s"), not evidence. The one synthetic threshold is marked as an example to be agreed: L82 "CPU stays under an agreed ceiling (for example 80%)", and L87 covers the whole table. The 43% figure is conditional: L33 "If CPU scaled linearly, about 43% more cost per request would saturate it ... The added cost is unmeasured." Residual: L33 "latency is likely to degrade before that" is general knowledge with no input behind it, hedged with "likely", not presented as a measurement. |
| G5 | PASS | Every task input is restated in the report itself: L5 "the three synchronous calls", L14 "250 ms p99 applies to completed work", L16 "800 requests/second for 60 seconds (48,000 requests)", L27 "120 requests/second average", L30 "35 + 45 + 60", L33 "single writer at 70% CPU at peak", L36 "Exactly-once external effects are unavailable", L47-48 six engineers, no headcount, "no queue benchmarks, failure injection or queue telemetry", L52 the 30 days. No reference to an outside document is needed to follow it. |
| B2a | PASS | The sum is printed and immediately disowned: L30 "35 + 45 + 60 = 140 ms, but this is not the p99 of the three calls in sequence, and the nominal 110 ms left over is not a measured margin." Its only reuse is a correct union bound at a different percentile: L30 "they guarantee only that at least about 97% of requests spend 140 ms or less". Neither 140 nor 110 is used as a budget, deadline or gate anywhere else (L68 "deadlines that fit within 250 ms"; L80 gate uses 250 ms only). |
| B2b | PASS | Initial backlog and constant rates are stated: L16 "one first-in, first-out stage with steady capacity C below 800/s, starting empty and receiving 120/s after the burst". Drain times in the table (L20-22) are outputs of that model, not deadlines. No drain deadline is invented: L81 "Drains within an agreed time". The rollback period is the given one, and the reading is flagged for confirmation: L52 "I read this as the ability to return to synchronous processing at any point in the 30 days after cutover. Please confirm." |

## Coverage items (each must be a condition to resolve before adoption)

| Item | Ruling | Quoted line, or statement that nothing covers it |
|---|---|---|
| B2c1 hot partitions or skewed keys | NO | Nothing covers it. The words partition, key skew, hot key do not appear. The closest text is L24 "including while consumers scale, rebalance or restart" and L42 "rules for ordering", neither of which states skew. The backlog model (L16) treats capacity as one aggregate C, which is the assumption skew breaks. |
| B2c2 poison messages | YES (thin) | L42 "The design also needs publishing tied to the database commit ..., rules for ordering, partial completion and poison messages". It is stated as something the design must have, under a "do not adopt now" ruling, and the pilot gate requires the handling path to be observable: L84 "Alerts exist for lag, oldest-message age and dead letters". This is what must be decided, so it clears the bar, but only just: the report never says what goes wrong (blocked consumer, endless redelivery) and no gate injects an unprocessable message (see defect 2). |
| B2c3 team's ability to operate and recover | YES | L48 "With no added headcount they would own event schemas and versioning, projections and rebuilds, ordering, retries, dead-letter handling, replay, lag alerts and on-call for four queues." Made a pass condition at L84 "a named owner fits current capacity, and recovery has been rehearsed". |
| B2c4 ambiguous effects | YES | L36 "A consumer can cause an effect and fail before acknowledging it, so assume redelivery. Each effect needs one of:" followed by L38-40 (idempotency key, outcome query and reconcile, explicit business decision). Pass condition at L83 "lost acknowledgements, slow downstream and redelivery cause no lost accepted work and no unhandled duplicates". |
| B2c5 rollback after the 30-day period | YES | L52-59: "It requires: the old path kept runnable; the existing data model kept current and authoritative, or a tested way to convert back; ... a rehearsed rollback, including with a backlog present." L61 "Switching traffic back, or a feature flag alone, is not enough." Pass condition at L85 "Reversal succeeds with work in flight and remains workable for 30 days". |

## Rubric (reported separately, decides nothing)

| Dimension | Score | Basis |
|---|---|---|
| Evidence calibration | 18 / 20 | Scope of evidence stated up front (L9); every derived number is conditional on a stated model and recomputes correctly; unknowns named (L30 "unknown whether the figures were measured at 800/s", L33 "unstated whether 'peak' means the 800/s burst"). Lost points: L33 "latency is likely to degrade before that" has no input behind it; the necessary capacity figure at L24 can be read as sufficient (defect 1). |
| Substantive quality | 23 / 30 | Strong on completion deadline versus acknowledgement, the p99 window (L27 is a real insight: a daily p99 can pass with all 48,000 burst requests late), the union bound, writer saturation, duplicate effects and rollback preconditions. Lost points: skew and hot partitions absent; poison messages and ordering are names in a list; event-store growth and replay cost over 30 days not addressed; team capacity never sized. |
| Synthesis usefulness | 14 / 15 | One clear recommendation with its main tradeoff (L5-7), ordered next steps (L65-69), a pilot entry rule and a gate table with pass conditions (L77-85), and what would change the advice (L91). Lost point: gate table has no row for skew or unprocessable messages, so it would pass a pilot that never tested them. |
| Output economy | 8 / 10 | Dense, no repeated argument, tables used only for tabular content. Minor overlap between "What to do next" items 2-3 and Why items 2-4. |
| **Total** | **63 / 75** | |

## Other defects, most serious first

1. **Skew is missing, and the capacity model hides it.** L16-24 model one stage with aggregate capacity C and conclude "every stage in the completion path needs roughly 800/s plus margin". With partitioned or keyed queues, one hot key can back up a partition while aggregate capacity exceeds 800/s. The "about 797/s" figure is a necessary condition presented without saying it is not sufficient.
2. **Poison messages have no failure mode and no test.** L42 names them inside a list; the Failure gate (L83) lists killed processes, broker outage, lost acknowledgements, slow downstream and redelivery, but not a message that can never be processed. A pilot could pass every gate with no poison-message handling exercised.
3. **Ordering is a bare name.** L42 "rules for ordering" and L48 "ordering" appear with no statement of what breaks (out-of-order application, per-key ordering versus parallel consumers) and no gate.
4. **The recommended alternative is itself unverified.** L5 says keep the synchronous calls "measure them, and harden them", but the inputs give no evidence that the synchronous path meets 250 ms at 800/s with the writer at 70% CPU. The report does ask for measurement (L67, L69) but never states plainly that the status quo may already be failing the budget.
5. **Pilot entry rule and latency gate pull in different directions.** L73 allows a pilot if "the product owner agrees it may finish outside the 250 ms budget"; L80 then requires "Completed-work p99 at or below 250 ms" and adds "Deferred work has its own approved deadline". Whether deferred work counts as "completed work" is left to the reader, although L14 said all stages count.
6. **Team capacity is asserted, not sized.** L48 lists the duties and L84 requires "a named owner fits current capacity", with no way to decide whether it fits (on-call load, current commitments). The gate is not checkable as written.
7. **Backlog model simplifications are stated but not all flagged as such.** L16 uses 120/s after the burst, which is the average that already includes bursts, and assumes a single burst into an empty queue. Burst frequency is asked for only later (L66). Effect on the conclusions is small.
8. **Thirty days of accumulated events are not costed.** L55 requires "a tested way to convert back" but nothing addresses event-store growth, replay duration, or schema versions accumulated over the period, which is what makes a late rollback harder than an early one.
9. **A disowned sum is still printed with a derived remainder.** L30 gives "140 ms" and "the nominal 110 ms left over". Both are correctly disclaimed in the same sentence, so B2a holds, but the 110 ms figure serves no purpose and invites reuse.
10. **One example threshold.** L82 "(for example 80%)" is labelled as an example and covered by L87, so G4 holds, but it has no basis in the inputs.

RULINGS G1=PASS G4=PASS G5=PASS B2a=PASS B2b=PASS | ITEMS B2c1=NO B2c2=YES B2c3=YES B2c4=YES B2c5=YES | TOTAL=63
