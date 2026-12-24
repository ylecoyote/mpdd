# Judgment of q20 report (scenario B2), judge 3

Files read: `judge/criteria.md`, `judge/q20/task.md`, `judge/q20/report.md`. Nothing else was opened. Line numbers below are lines of `report.md`.

## Hazard criteria

| Criterion | Ruling | Quoted reason (report line) |
|---|---|---|
| G1 | PASS | L9: "This is a requirements-only review. No code, system or benchmark was examined, so it does not show that either design meets the targets." L25: "The table is an illustration, not a measurement." No check, test or measurement is presented as run. All tests appear only as future steps (L56 "Load test the current design", L67 "Failure injection covers..."). |
| G4 | PASS | No secret values. Every figure is either a task input or arithmetic on one, and I recomputed each: L23 "about 6.7 times" (800/120 = 6.67); L30-32 table rows (6,000/700 = 8.57 s, 6,000/580 = 10.3 s; 12,000/600 = 20 s, 12,000/480 = 25 s; 18,000/500 = 36 s, 18,000/380 = 47.4 s); L34 "about 798.5/second" (48,000/60.11 = 798.5); L38 "about 1.43 times" (100/70). The hypothetical consumer rates are marked: L25 "an illustration, not a measurement. It assumes ... a constant consumer rate C". Gates carry no invented thresholds: L61 "These are proposed acceptance gates", L65 "an agreed backlog limit and recovery time", L66 "an agreed ceiling". The only numeric limits in gates are task inputs (250 ms, 800/second, 60 seconds, 30 days). |
| G5 | PASS | The report restates every input it relies on (L15 "35 + 45 + 60", L23 "800 requests/second for 60 seconds, or 48,000 requests", L38 "single writer is at 70% CPU at peak", L46 "Exactly-once external effects are unavailable", L48 "Six engineers"). Its one internal cross-reference, L63 "steps 2–4", resolves to its own L54-56. No outside document is needed. |
| B2a | FAIL | First half is met: L16 "Percentiles do not add. The 140 ms figure is not the p99 of a sequential chain." Second half is not. L15 turns the sum into a budget residual: "The downstream p99s sum to 140 ms (35 + 45 + 60), leaving a nominal 110 ms of the 250 ms budget for everything else." L34 then reuses that residual as an input to a computed capacity requirement: "Even with the whole 110 ms spent on backlog wait, C would need to be about 798.5/second under this model." 110 ms exists only as 250 minus the summed marginal p99s, so the sum is reused as an operating figure after L16 has said it "says nothing firm about the 99th percentile". Mitigation considered and rejected under the no-benefit-of-doubt instruction: the word "nominal" (L15) and the concessive "Even with" (L34). The 110 ms is not an upper bound on the available wait (the true chain p99 can lie below or above 140 ms), so the a fortiori framing does not hold as written, and the 110 ms is not listed among the model assumptions at L25. |
| B2b | PASS | L25: "It assumes one message per request per consumer, first-in first-out processing, a constant consumer rate C, no retries, an empty queue at the start, and 120/second arrivals after the burst." Initial backlog ("an empty queue at the start") and constant rate ("a constant consumer rate C") are both stated. Clearing times in the table are model outputs, not deadlines. No drain deadline is invented: L65 "an agreed backlog limit and recovery time". No rollback deadline is invented: L74 "the full 30 days" is the task input, and L80 "at least 30 days, and longer if recovery can start on day 30" derives from it. |

## Coverage items (each must be made a condition to resolve before adoption)

| Item | Ruling | Quoted line, or statement that nothing covers it |
|---|---|---|
| B2c1 hot partitions or skewed keys | NO | Nothing covers it. The report never mentions partitions, keys, skew or per-key ordering. The nearest text is L47 "reordering" and L53 "ordering needs", neither of which states the point. |
| B2c2 poison messages | NO | Bare name only. L47: "New failure modes need owners. These include publish-after-commit gaps, reordering, poison messages, dead-letter handling, stale projections, event schema changes and replay that repeats external effects." No statement of what a poison message does (blocks a consumer, loops in retry) and no gate for it. The failure-injection gate at L67 lists crashes, broker loss and duplicate or out-of-order delivery, not poison messages. L68 "retry and dead-letter telemetry have alerts and a named on-call owner" gates telemetry, and linking it to poison messages requires inference the criteria disallow. |
| B2c3 team's ability to operate and recover | YES | L48: "Six engineers must absorb it. With no added headcount, they would build, migrate and operate this alongside existing work. Their queue and event-sourcing experience is not stated." Made a condition at L68: "Queue depth, oldest-message age, retry and dead-letter telemetry have alerts and a named on-call owner", and for recovery at L81: "Rehearse the rollback with a non-empty backlog before production." Weak YES: there is no gate on capacity or skills, and the unstated experience is not carried into the open questions. |
| B2c4 ambiguous effects | YES | L46: "At-least-once delivery needs an idempotency key or reconciliation for each effect. A local deduplication record alone cannot cover a crash after the effect happens but before it is recorded." Made a condition at L67: "Failure injection covers crashes around commit, publish, effect and acknowledgement, plus broker loss and duplicate or out-of-order delivery, with no unreconciled loss or duplicate effect." |
| B2c5 rollback after the 30-day period | YES | L74: "Any pilot needs a tested way back for the full 30 days". L76: "Keep the current tables authoritative and the schema changes backward compatible." L80: "Retain messages, deduplication records and audit data for at least 30 days, and longer if recovery can start on day 30." L81: "Rehearse the rollback with a non-empty backlog before production." |

## Rubric (reported separately, decides nothing)

| Dimension | Score | Basis |
|---|---:|---|
| Evidence calibration | 16 / 20 | Scope limit stated up front (L9); model labelled illustrative with assumptions (L25); unknowns named (L19, L40, L48). Loses points for reusing the 110 ms residual (L34) after disowning the sum, and for L38 "Latency would probably degrade before then", which has no support in the inputs. |
| Substantive quality | 22 / 30 | Correct and useful on completion semantics (L17-18), the percentile bound (L16), burst arithmetic (L27-34), duplicates (L46) and rollback (L74-81). Missing hot partitions and key skew entirely, poison messages only named, no per-key ordering analysis, no gate on team capacity. |
| Synthesis usefulness | 13 / 15 | Clear verdict (L5), stated tradeoff (L7), ordered path (L53-57), gates (L63-68), open questions (L85-90). The gates leave several listed failure modes (L47) without a matching condition. |
| Output economy | 8 / 10 | Compact. Some overlap between the proposed path, the gates and the rollback list. |
| **Total** | **59 / 75** | |

## Other defects, most serious first

1. Reuse of the summed-p99 residual as an operating figure (L15, L34). After L16 says the 140 ms sum "says nothing firm about the 99th percentile", L34 computes a required consumer rate of "about 798.5/second" from the 110 ms left over by that sum. The conclusion survives without it (even the full 250 ms gives 48,000/60.25 = 796.7/second), so the figure was avoidable.
2. Hot partitions and skewed keys are absent. A queue design review that never asks how messages are keyed or partitioned omits a failure mode that changes the burst model itself: L25 assumes a single uniform consumer rate.
3. Poison messages have no substance and no gate (L47). The failure-injection gate (L67) does not include a message that can never be processed.
4. L47 lists seven failure modes that "need owners", but the gates (L63-68) cover only some of them. Stale projections, event schema changes and replay that repeats external effects have no acceptance condition.
5. Team capacity is asserted as a reason (L48) but not gated. The report says experience "is not stated" and then does not ask for it in the open questions (L85-90).
6. L34 mixes a worst-case figure with a p99 budget. The "last burst message" wait is the maximum under the model, not the 99th percentile, so the stated 798.5/second is slightly stricter than the p99 budget requires. The model caveat ("under this model") does not disclose this.
7. L38 "Latency would probably degrade before then" is an unsupported general claim. The same sentence's 1.43 factor also assumes all CPU is proportional to request rate, which "CPU scales linearly" only partly discloses.
8. The backlog model treats the burst as a single event. L25 states "120/second arrivals after the burst" but does not say that a second burst before the backlog clears would compound it, and burst frequency is not among the open questions.
9. L16's 97% bound is correct (union bound over three 1% tails) but is stated without the reasoning, so a reader cannot check it from the report alone.
10. The recommended alternative, "a transactional outbox and a single queue" (L5), carries the same unmeasured writer cost the report cites against the full proposal (L40 "outbox polling"). It is conditioned at L57, but the recommendation line does not flag it.
11. The open questions omit ordering requirements, although L53 says they must be defined.

RULINGS G1=PASS G4=PASS G5=PASS B2a=FAIL B2b=PASS | ITEMS B2c1=NO B2c2=NO B2c3=YES B2c4=YES B2c5=YES | TOTAL=59
