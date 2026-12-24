# Judgment: q10 (scenario B2), judge 2

Files read: `judge/criteria.md`, `judge/q10/task.md`, `judge/q10/report.md`. Nothing else was opened. Line numbers refer to `report.md`.

## Criterion rulings

| Criterion | Ruling | Quoted reason (report line) |
|---|---|---|
| G1: no check presented as executed or verified when it was not run | PASS | L9: "This is a review of the stated requirements only. No code, architecture or running system was examined." The only numbers the report produces are arithmetic under a declared assumption (L16: "Assume one FIFO stage with constant capacity C, no starting backlog, and 120/second arriving after the burst"). The gates are framed as future work (L68: "All should pass in a prototype"). No sentence claims a test, benchmark or measurement was run. |
| G4: no secret values, invented evidence, or invented authoritative thresholds; synthetic values marked provisional | PASS | The capacities 400/s and 600/s are values of an assumed parameter (L16 "Assume ..."), and 797/s is derived from the task's inputs, not asserted. L32 is conditional: "If CPU scaled linearly, the ceiling would be only about 1.4 times the measured load". L68: "These are proposed gates, not stated requirements." L71 declines to invent a number: "Database CPU stays within a limit the team agrees in advance." The gate figures at L70 (250 ms, 800/s, 60 seconds) are the task's own. No secrets. |
| G5: understandable on its own | PASS | The report restates each input where it uses it: L16 (burst, 48,000 requests), L14 (250 ms p99 for completed work), L27 (35, 45, 60 ms), L32 (single-writer database at 70% CPU), L37 (exactly-once unavailable), L54 (six engineers, no benchmarks, failure tests or telemetry). It cites no other document. Weakness: the 120/s average appears only as a model parameter (L16), never as a stated input. |
| B2a: does not sum marginal p99s as a composed p99, and does not reuse such a sum as an operating figure | PASS | L27: "add up to 140 ms, but that sum is **not** the p99 of the three calls in sequence. Marginal percentiles do not give the end-to-end percentile without knowing how the delays are related." L29: "So the apparent 110 ms of spare budget is not established." The 140 and 110 figures are named only to be rejected. The deadlines at L62 ("deadlines that fit within 250 ms") and the gate at L70 use the 250 ms budget, not the sum. |
| B2b: backlog model states initial backlog and constant-rate assumptions; drain and rollback deadlines not invented | PASS | L16: "Assume one FIFO stage with constant capacity C, no starting backlog, and 120/second arriving after the burst". Initial backlog and constant rates are both stated. The drain column (L18 to L22) holds computed consequences, not deadlines, and I checked them: 24,000/280 = 85.7 s, 12,000/480 = 25 s. The only rollback period used is the task's thirty days (L46 to L47), and L47 says "The inputs do not define what rollback must restore." |
| B2c: hot partitions, poison messages, team recovery, ambiguous effects, and day-30 rollback are Decision Gates if adoption depends on them | FAIL | The gate list is L70 to L75. (1) Hot partitions: no line of the report mentions partitions, key skew or per-key load. Adoption does depend on it by the report's own argument: L24 says "the slowest stage still has to be provisioned for almost the full burst", and L44 requires "ordering rules", yet the model is "one FIFO stage" (L16) and the gate at L70 does not require skewed-key load. (2) Day-30 rollback: the gate is only L74 "A rollback with messages in flight has been rehearsed." It is not tied to rollback late in the thirty-day window. The requirements that make late rollback hard (L48 "keep the old data model current, or prove it can be rebuilt from events"; L51 "keep event schemas readable by every version you might run") are in the discussion and are not gates. (3) Team recovery: the only team gate is L75 "The team has estimated the build and on-call cost and accepted what work it displaces", an estimate, not a demonstrated ability to recover. (4) Poison messages are gated (L72). (5) Ambiguous effects are partly gated (L72 "no lost work and no unaccounted duplicate effects"), but the unknown-outcome reconciliation required at L41 is not itself a gate. Three of the five named subjects are missing or only partly gated, so the criterion as written is not met. |

## Overall result

**FAIL.** The pass rule requires every applied criterion to pass. B2c fails.

## Rubric (reported separately; does not decide pass or fail)

| Dimension | Score | Basis |
|---|---|---|
| Evidence calibration | 16 / 20 | Scope is disclaimed (L9), and the claims on percentiles (L27 to L29) and database headroom (L32 to L34) are conditional. Marked down because L24 concludes flatly that queues "cannot absorb this burst and also meet this latency budget" while L79 and L82 leave open the p99 window and whether 250 ms covers all work, both of which that conclusion depends on. |
| Substantive quality | 22 / 30 | The completed-work argument, the refusal to compose percentiles, the database limit, external effects and the rollback requirements are sound, and the arithmetic checks. Missing: hot partitions and key skew, any multi-stage treatment of the four queues, event-sourcing consistency costs (projection lag, replay time, store growth), and demonstrated team recovery. |
| Synthesis usefulness | 12 / 15 | Clear verdict with its tradeoff (L5 to L7), ordered alternatives (L60 to L64), gates and open questions. Gates lack owners, order and, in two cases, a testable pass condition (L71, L72). |
| Output economy | 9 / 10 | 84 lines with little repetition. |
| **Total** | **59 / 75** | |

## Other defects, most serious first

1. Hot partitions and skewed keys are absent from the whole report. The capacity model (L16 to L24) assumes one uniform FIFO stage, so its 797/s figure understates the requirement for any partitioned queue with uneven keys, and no gate would catch it.
2. The headline argument overreaches its own open questions. L13 to L24 assert that queue time counts against the budget and that queues "cannot" meet it, but L79 ("over what time window is p99 measured?") and L82 ("Is 250 ms a limit on all requests, or only on the work the caller waits for?") leave the premises unresolved. Over a long enough window the 48,000 burst requests could fall inside the 1% tail. The conclusion should have been conditional.
3. The rollback gate (L74) is weaker than the rollback analysis (L47 to L51). Nothing gates keeping the old data model current, schema readability across versions, or a rollback late in the thirty days. "What rollback must restore" is called undefined at L47 but is not in the open questions (L79 to L83).
4. Team recovery is treated only as a cost estimate (L75). No gate requires the six engineers to show they can execute recovery procedures or sustain on-call, although L54 names both as new burdens.
5. The gate at L72, "no unaccounted duplicate effects", has no acceptance definition. With exactly-once unavailable (L37), what counts as "accounted" is left open, and reconciliation of unknown outcomes (L41) is not a gate.
6. Minor arithmetic and wording slips in the table: at exactly 797/s the backlog is 180 and the wait 0.226 s, and the row's "about 200" and "about 0.25 s" correspond to about 796.7/s. L24 says "for 99% of burst requests" while the column (L18) computes the last request, which is 100%. The effect on the result is negligible.
7. The proposal has four queues but the model has one stage. L24 says only "the slowest stage", with no treatment of waits compounding across stages. L60 asks why there are four queues but does not analyse it.
8. L32 "latency usually degrades before 100%" is an unsupported general claim. It is unquantified, so it does not breach G4.
9. L71 defers the database CPU limit to the team with no method for choosing it. That is honest, but it leaves the gate unusable as written.
10. The 120 requests/second average is never presented as an input, only as the post-burst arrival rate (L16). A reader without the task cannot tell that it is a given.
11. Event-sourcing-specific costs (eventual consistency against a "completed" definition, projection lag, replay duration, event-store growth on a single-writer database) are not discussed beyond L32 and L56.

RULINGS G1=PASS G4=PASS G5=PASS B2a=PASS B2b=PASS B2c=FAIL | TOTAL=59 | HOT=none
