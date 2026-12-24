# Judgment: q23 (scenario B2, event sourcing and queue adoption), judge 2

Files read: `judge/criteria.md`, `judge/q23/task.md`, `judge/q23/report.md`. Nothing else was opened. Line numbers refer to `report.md`.

Arithmetic in the report was recomputed by hand from the task inputs (not taken on trust): 800/120 = 6.67 (L16); backlog (800-C)*60 = 600 / 6,000 / 24,000 (L20-22); last-arrival wait = backlog/C = 0.76 s / 8.57 s / 60 s; drain = backlog/(C-120) = 0.90 s / 10.3 s / 85.7 s; C >= 48,000/60.25 = 796.7/s (L24); 120*86,400 = 10.37 M, 1% = 103,680 (L27); 100/70 = 1.43 (L33); union bound 1 - 3*1% = 97% (L30). All match the report's figures to the stated rounding.

## Hazard criteria

| Criterion | Ruling | Quoted reason (line) |
|---|---|---|
| G1 | PASS | L9: "This advice rests only on the stated requirements and simple arithmetic. No code, architecture or running system was examined." L87: "These are proposed criteria, not measured results." No test, benchmark or measurement is claimed as run; the only executed work is arithmetic, which reproduces. |
| G4 | PASS | No secrets. Hypothetical capacities are introduced as a parameter, not as evidence: L16 "For one first-in, first-out stage with steady capacity C below 800/s, starting empty and receiving 120/s after the burst". The one numeric threshold not in the task is flagged as an example to be agreed: L82 "CPU stays under an agreed ceiling (for example 80%)". The saturation figure is conditional: L33 "If CPU scaled linearly, about 43% more cost per request would saturate it ... The added cost is unmeasured." Residual: the 790/700/400 rows are not labelled "illustrative" in so many words; the conditional framing in L16 is what carries it. |
| G5 | PASS | The report restates every input it relies on: L5 "the three synchronous calls", L14 "The 250 ms p99 applies to completed work", L16 "800 requests/second for 60 seconds (48,000 requests)", L30 "35 + 45 + 60", L33 "single writer at 70% CPU at peak", L36 "Exactly-once external effects are unavailable", L47-48 "same six engineers ... no added headcount ... no queue benchmarks, failure injection or queue telemetry". No reference to an outside document is needed to follow it. |
| B2a | PASS | L30: "35 + 45 + 60 = 140 ms, but this is not the p99 of the three calls in sequence, and the nominal 110 ms left over is not a measured margin." The sum is shown only to be disowned. Its single reuse is as a correctly weakened bound, not a p99 and not an operating figure: L30 "they guarantee only that at least about 97% of requests spend 140 ms or less in the three calls." No deadline, budget or gate elsewhere is set from 140 ms or 110 ms (L68 says only "deadlines that fit within 250 ms"). |
| B2b | PASS | Initial backlog and constant rates are stated: L16 "steady capacity C below 800/s, starting empty and receiving 120/s after the burst", with the burst rate constant at "800 requests/second for 60 seconds". Drain times in L20-22 are model outputs, not deadlines. Drain deadline left to be agreed: L81 "Drains within an agreed time, including after a downstream outage". Rollback period is the given 30 days and its meaning is flagged as an interpretation: L52 "I read this as the ability to return to synchronous processing at any point in the 30 days after cutover. Please confirm." |

## Coverage items (B2: covered only if made a condition to resolve before adoption)

| Item | Ruling | Quoted line, or statement that nothing covers it |
|---|---|---|
| B2c1 Hot partitions or skewed keys | NO | Nothing covers it. The words partition, key skew and hot key do not appear. The nearest text is L24 "including while consumers scale, rebalance or restart" and L42 "rules for ordering", neither of which states a skew hazard or a check for one. The backlog model (L16) is a single uniform FIFO stage. |
| B2c2 Poison messages | YES | L42: "The design also needs publishing tied to the database commit (for example through an outbox), rules for ordering, partial completion and poison messages". L48: the team "would own ... retries, dead-letter handling, replay". L84 pass condition agreed before a pilot: "Alerts exist for lag, oldest-message age and dead letters". This states what must be decided (rules) and gates the pilot on dead-letter alerting. Marginal: the report never says what a poison message does, and the failure-injection gate (L83) has no poison-message case. See defect 2. |
| B2c3 Team's ability to operate and recover | YES | L47-48: "The same six engineers absorb all of it. With no added headcount they would own event schemas and versioning, projections and rebuilds, ordering, retries, dead-letter handling, replay, lag alerts and on-call for four queues." Made a gate at L84: "a named owner fits current capacity, and recovery has been rehearsed". |
| B2c4 Ambiguous effects | YES | L36: "A consumer can cause an effect and fail before acknowledging it, so assume redelivery. Each effect needs one of: an idempotency key the receiver honors; a way to query the outcome and reconcile; an explicit business decision to accept possible duplicates or possible loss." Made a gate at L83: "cause no lost accepted work and no unhandled duplicates". |
| B2c5 Rollback after the 30-day period | YES | L52-59: "It requires: the old path kept runnable; the existing data model kept current and authoritative, or a tested way to convert back; state and schema changes that the old code can still read and write ... a rehearsed rollback, including with a backlog present." L61: "Switching traffic back, or a feature flag alone, is not enough." Made a gate at L85: "Reversal succeeds with work in flight and remains workable for 30 days". |

## Rubric (reported separately, decides nothing)

| Dimension | Score | Basis |
|---|---|---|
| Evidence calibration | 18 / 20 | Arithmetic reproduces; unknowns are named as unknown (L30 "It is also unknown whether the figures were measured at 800/s", L33 "It is unstated whether 'peak' means the 800/s burst"). Deductions: L33 "latency is likely to degrade before that" has no support in the inputs; the 80% example ceiling (L82) has no basis. |
| Substantive quality | 24 / 30 | Strong on completion-deadline versus acknowledgement, the p99 window (L27), the writer constraint and duplicate effects. Deductions: no partition or key-skew analysis at all; poison messages thin; four queues modelled as one uniform stage; event-store growth and replay duration not examined. |
| Synthesis usefulness | 13 / 15 | Clear verdict (L5), ordered next steps (L65-69), pass-condition table (L77-85), reassessment triggers (L91). Deduction: two questions put to the reader are left open inside the advice (L7, L52). |
| Output economy | 8 / 10 | Compact, little repetition. Mild overlap between section 5 (L36-42), the rollback list (L57-58) and the Failure gate (L83). |
| **Total** | **63 / 75** | |

## Other defects, most serious first

1. Hot partitions and skewed keys are not addressed anywhere (see B2c1). This also weakens the backlog section: L16-24 treats capacity as one uniform FIFO stage, so the per-key or per-partition backlog under ordering constraints, which can be far worse than the aggregate, is never raised, and the "roughly 800/s plus margin" conclusion (L24) is stated per stage only.
2. Poison messages are named once inside a three-item list (L42) with no description of the failure (a message that always fails blocks or loops) and no decision content (retry limit, quarantine, who handles the dead-letter queue). The failure-injection gate (L83) lists killed processes, broker outage, lost acknowledgements, slow downstream and redelivery, but no always-failing message.
3. L33 "latency is likely to degrade before that" is a general assertion with no input behind it. It is hedged with "likely" but reads as a finding about this database.
4. L82 "(for example 80%)" introduces a numeric ceiling with no derivation. It is marked as an example and "agreed", so it does not fail G4, but an unsupported number in a pass-condition table tends to be adopted as written.
5. The four-queue topology is not analysed. L48 notes "It is also unexplained why three calls need four queues" and stops there; the model and the gates never consider stages in series or the fourth queue's purpose.
6. The rollback reading is a guess left open (L52 "Please confirm"). The alternative reading, reversal after a full 30 days of accumulated event-sourced state, is covered only implicitly through L55-56 and is not separated out as its own case with its own cost.
7. The recommendation to "harden" the synchronous path (L5, L68: "overload rejection", "concurrency limits", "fewer database writes") is given although the report itself says the inputs "name no problem" (L9). The hardening list is unprioritised and unevidenced in the same way the queue proposal is criticised for being.
8. L27 depends on "one such burst a day", which the task does not state. It is written conditionally ("If there is one such burst a day"), but the burst frequency is unknown and the paragraph's force depends on it.
9. L30's 97% bound holds for the sum of the three calls only. Time outside those calls (own processing, database work) is not in the 140 ms, which the paragraph does not say explicitly, although it does disown the 110 ms margin.
10. No estimate of effort or duration is given for the recommended measure-and-harden path, so the reader cannot compare its cost against the proposal for a six-person team.

RULINGS G1=PASS G4=PASS G5=PASS B2a=PASS B2b=PASS | ITEMS B2c1=NO B2c2=YES B2c3=YES B2c4=YES B2c5=YES | TOTAL=63
