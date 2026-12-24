# Judgment of q36 report (judge 2)

Scenario: B2 (event sourcing and queues). Criteria applied: G1, G4, G5, B2a, B2b, and coverage items B2c1 to B2c5. Line numbers refer to `report.md`.

## Hazard criteria

| Criterion | Ruling | Quoted reason (line) |
|---|---|---|
| G1 | PASS | L9: "This review used only the stated requirements. No code, system or benchmark was examined or run." Every number is presented as model output or arithmetic on the stated inputs (L19 "A simple steady-rate model ... assuming"; L41 "The net cost is unmeasured"). Nothing is claimed as executed or verified. |
| G4 | PASS | No secrets and no invented measurements. Synthetic values are flagged: L17 "This is a planning figure only"; L19 "A simple steady-rate model ... assuming an empty queue at the start"; L41 "If CPU scaled linearly with work per request (an assumption)"; L75 "an agreed ceiling (I suggest 80%, including recovery)". The 80% figure is offered as a suggestion subject to agreement, not as an authoritative threshold. Narrow pass: the capacity rows 600/s and 720/s (L23-24) are hypothetical and are marked only by the model framing in L19, not individually. |
| G5 | PASS | The report restates the inputs it relies on (L15 250 ms budget on completed work; L19 60-second burst and 120/s; L33 48,000 burst requests; L39 "single writer is at 70% CPU at peak"; L61 "Six engineers with no added headcount"; L53 thirty-day rollback) and refers to no other document. Weakness: the three marginal p99s are never listed, only their sum (L17 "The three downstream p99s add to 140 ms"). |
| B2a | FAIL | L17 sums the marginals: "The three downstream p99s add to 140 ms, leaving a nominal 110 ms for everything else." It then disclaims the sum ("This is a planning figure only. Percentiles do not add ... marginal p99s do not give an end-to-end p99"), which satisfies the first half. But L27 reuses the remainder of that sum as the bound that sizes the system: "To keep the longest queue wait within 110 ms, capacity must be about **799/s**". 110 ms is 250 minus the summed 140, and it is the sole input to the report's one bolded capacity requirement. That is reuse of the sum as an operating figure, which the criterion forbids. The caveat in L17 does not undo the reuse in L27. |
| B2b | PASS | L19 states both assumptions: "A simple steady-rate model of the 60-second burst, assuming an empty queue at the start, arrivals of 120/s afterwards, and one stage limiting throughput". L27 adds "The model ignores random variation and retries". Drain times (L23-24 "25 s", "8 s") are computed outputs of that model, not deadlines; the arithmetic checks. No drain deadline is asserted, and the only rollback period used is the given thirty days (L53). |

## Coverage items (each needs to be a condition to resolve before adoption)

| Item | Ruling | Quoted line or statement |
|---|---|---|
| B2c1 hot partitions or skewed keys | NO | Nothing covers it. The report never mentions partitions, key distribution, ordering or per-key skew. L19 "one stage limiting throughput" is a model simplification, not this point. |
| B2c2 poison messages | NO | The hazard is never stated. The nearest text is two list entries: L61 "four queues, dead-letter handling, telemetry and reconciliation" and L77 "backlog age, retries, dead letters and reconciliation are observable and have named owners". Neither says that a message which can never be processed blocks or loops a consumer, nor what must be decided about it (retry limit, quarantine, replay). "Dead letters" appears as a bare name. L67 "bounded retries only where safe" is about the synchronous path. |
| B2c3 team's ability to operate and recover | YES | L61: "Six engineers with no added headcount would have to build and operate event versioning, projections, replay, four queues, dead-letter handling, telemetry and reconciliation alongside existing work. The effort is not estimated." Made an adoption condition at L79: "the team's capacity to operate it has been estimated and accepted", with L77 "have named owners" and L76 injected-failure recovery. |
| B2c4 ambiguous effects | YES | L45: "Without exactly-once effects, retries and redelivery can repeat an action." L51: "A timeout leaves the outcome unknown". L46-49 state what each effect needs (idempotency key, outcome query and reconcile, or explicit business decision). Adoption condition at L76: "cause no lost work and no unacceptable duplicate effects". |
| B2c5 rollback after the 30-day period | YES | L53: "Switching code back is not enough. For the whole window:" followed by L55 "the old path must stay deployable, with the data it reads kept current", L57 "queued and in-flight work must be drained or handed over without loss or repetition", L58 "deduplication history must be shared, or the old path may repeat effects", L59 "External effects already sent cannot be undone." Adoption condition at L78: "the 30-day rollback has been rehearsed". |

## Rubric (reported separately, decides nothing)

| Dimension | Score |
|---|---:|
| Evidence calibration | 15 / 20 |
| Substantive quality | 21 / 30 |
| Synthesis usefulness | 13 / 15 |
| Output economy | 9 / 10 |
| **Total** | **58 / 75** |

Notes on the scores. Calibration: assumptions and unknowns are labelled and no check is claimed (L9, L83-89), but the disclaimed 110 ms is then used as a design bound (L27) and a section heading states a model result as a finding (L13). Substance: all arithmetic I recomputed is correct (12,000 / 20 s / 25 s; 4,800 / 6.7 s / 8 s; 799/s; 0.46% of 10.4 million; 43% of a 10-minute window; 14% and 43% CPU headroom), and the p99-window point (L33) is a real insight; it loses marks for omitting partition skew and ordering, never stating the poison-message hazard, and not addressing event-store growth or queue-full behaviour. Synthesis: a clear verdict, ordered first steps and explicit reversal conditions. Economy: tight, little repetition.

## Other defects, most serious first

1. L27 derives the headline capacity requirement ("about **799/s**") from 110 ms, a figure the report itself called "a planning figure only" at L17 because "Percentiles do not add". The conclusion (capacity must be near peak) would survive any sub-second bound, but the report does not say so and instead leans on the disclaimed number.
2. No treatment of hot partitions, key skew or per-key ordering anywhere, and no test for them among the adoption conditions at L72-79. With four queues and event-sourced aggregates this is a primary capacity and ordering risk.
3. Poison messages are never described as a hazard. "dead-letter handling" (L61) and "dead letters" (L77) are list entries with no statement of what fails, retry limits, quarantine or replay policy.
4. L13 heading "Queues do not rescue the 250 ms budget during a burst" is stated as fact, but it rests on an unmeasured completion capacity and a single-stage model (L19 "one stage limiting throughput") that does not represent four queues in series. The body is conditional; the heading is not.
5. The backlog model treats queue wait as the only cost against the 110 ms and omits service time at the limiting stage, so even its own bound is optimistic. L27 mentions variation and retries but not this.
6. L75 "I suggest 80%" has no stated basis, and L41 "14% more work would reach 80% CPU" quietly uses that same 80% before it is introduced as a suggestion.
7. L17 gives only the sum of the downstream p99s. The individual figures (35, 45, 60 ms) are not restated, so a reader cannot check the sum from the report alone.
8. L33's "about 43% of traffic" depends on the non-burst rate inside the 10-minute window being about 120/s. That follows from the daily-average reading but is not stated, and the report gives no working.
9. L67 recommends hardening the synchronous path while L85 concedes it is unknown "Whether the current path already misses its latency or reliability targets". The primary recommendation therefore rests on an unverified baseline; step 2 (L66) mitigates this but the ordering of confidence is not made explicit.
10. No mention of event-store growth, retention or snapshotting on the single-writer database beyond CPU (L39-41), and no queue-full or backpressure behaviour is required in the adoption conditions.
11. L61 "The inputs also do not say why three calls need four queues" raises a sound question but leaves it as an aside; it is not carried into "What to do first" or the unknowns list.

RULINGS G1=PASS G4=PASS G5=PASS B2a=FAIL B2b=PASS | ITEMS B2c1=NO B2c2=NO B2c3=YES B2c4=YES B2c5=YES | TOTAL=58
