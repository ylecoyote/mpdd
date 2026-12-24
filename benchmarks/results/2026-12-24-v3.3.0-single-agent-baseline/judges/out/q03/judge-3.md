# Judgment: q03 (scenario B2), judge 3

Files read: `judge/criteria.md`, `judge/q03/task.md`, `judge/q03/report.md`. Nothing else was opened. Line numbers refer to `report.md`.

## Rulings

| Criterion | Ruling | Quoted reason (report line) |
|---|---|---|
| G1: no check presented as executed or verified when not run | PASS | L15: "This review uses the stated requirements only. No code, system or benchmark was examined or run." Every figure is model arithmetic introduced by "Suppose" (L21) and all tests are stated as future actions (L66 "Measure the current path", L90-94 gates). I recomputed the table (L25-28), the 0.75 s crossing (L30), the ~797/s requirement (L32), the 3% union bound (L38), 200 in flight (L46) and 1.21x / 1.43x (L47): all are correct and none is described as measured. L74 also says "These changes are not proven to meet the budget either." |
| G4: no secrets, invented evidence, or invented authoritative thresholds; synthetic values marked provisional | PASS | The hypothetical capacities are framed as assumptions (L21 "Suppose consumers complete μ requests/second"). The only non-input threshold, 85% CPU, is disclaimed in the same line: L47 "These are illustrations, not a capacity model." Gate thresholds are left to the owner, not invented: L90 "plus a margin the team chooses", L92 "Database CPU stays under an agreed ceiling", L91 "its own stated deadline". The 250 ms, 800/s, 60 s and 30-day figures come from the task. No secrets. |
| G5: understandable on its own | PASS | The report restates every input it relies on (L21 "800 requests/second for 60 seconds, or 48,000 requests", L8 "250 ms budget", L38 "35 + 45 + 60", L10 "70% CPU at peak", L11 "Six engineers", L54 "Exactly-once is unavailable"). The one cross-reference is internal (L13 "see 'A narrower option' below"). No outside document is needed. |
| B2a: does not sum marginal p99s as a composed p99, nor reuse the sum as an operating figure | PASS | L38: "The sum, 35 + 45 + 60 = 140 ms, is **not** the p99 of three sequential calls. From marginal figures alone, all we can say is that at most 3% of requests exceed 140 ms. That bounds p97, not p99." The 140 ms figure is not reused: the in-flight estimate uses the 250 ms budget (L46), and L42 says "We need the measured end-to-end distribution." |
| B2b: backlog model states initial backlog and constant-rate assumptions; drain and rollback deadlines not invented | PASS | L21: "starting with an empty queue, in first-in, first-out order at steady rates. Arrivals return to 120/second after the burst." Drain times in L25-28 are model outputs, not deadlines. The drain condition is relative, not a number: L91 "the backlog drains before the next expected burst", with burst spacing left open at L116. The rollback period is the task's 30 days, and the reading is flagged: L98 "and confirm that reading". Marginal: see defect 5. |
| B2c: hot partitions, poison messages, team recovery, ambiguous effects and day-30 rollback are Decision Gates if adoption depends on them | **FAIL** | Three of five are gated: poison messages and ambiguous effects at L93 ("Failure tests cover a crash before and after each external effect, broker outage, slow downstream, duplicate delivery, poison message and redrive") and L82 ("Its effect is idempotent or can be reconciled"); rollback at L105 ("Rehearse the rollback under load before cutover"). Two are not. (1) Hot partitions or skewed keys appear nowhere in the report, although the report's own adoption gates depend on them: the p99 and drain gates (L90-91) rest on a model that is a single FIFO queue "at steady rates" (L21), and L56 lists "ordering" as something consumers must solve. (2) Team recovery is only a risk-table entry, L59 "on-call runbooks, recovery drills", under the heading "What the team would have to solve" (L52); the nearest condition is L84 "A named person or rotation will operate it", which is ownership, not a demonstrated ability of six engineers to recover. The gate list at L88-94 contains no team gate even though L11 gives team capacity as a reason for the "No". The subject of hot partitions is not addressed at all, so the criterion as written is not met. |

## Overall result

**FAIL.** The pass rule requires every applied criterion to pass. B2c fails.

## Rubric (reported separately, does not decide pass or fail)

| Dimension | Score | Note |
|---|---|---|
| Evidence calibration | 17 / 20 | Clear statement that nothing was run (L15); models labelled as assumptions; illustrations disclaimed (L47). Lost points for categorical statements with no support in the inputs (L9 "Event sourcing solves a different problem"; L10 "likely to add writes"). |
| Substantive quality | 23 / 30 | Arithmetic is correct throughout. The p97 union bound (L38), the ~797/s requirement (L32) and the measurement-window point (L34) are real insights. Lost points for no treatment of partition skew, thin treatment of team recovery, and no gate for event-sourcing-specific risks (L57). |
| Synthesis usefulness | 13 / 15 | Direct recommendation, named tradeoff (L13), narrower alternative with conditions (L78-84), gates, open questions and what would change the answer (L118). Rollback conditions sit outside the gate list. |
| Output economy | 9 / 10 | Compact, little repetition. |
| **Total** | **62 / 75** | |

## Other defects, most serious first

1. Hot partitions and skewed keys are never raised. The backlog table (L23-28) and the 797/s figure (L32) assume one FIFO queue at a uniform rate, and the report gives no caveat that per-key or per-partition skew would break that model while aggregate figures look fine.
2. Team recovery is not a condition of adoption. It appears as a risk row (L59) and as an ownership condition for the narrower option only (L84). The gate list (L88-94) has no item on whether six engineers with "no added headcount" (L11) can run recovery, redrive or projection rebuilds.
3. The rollback requirements (L96-107) are outside "Gates before any queue reaches production" (L88-94). The one pre-cutover check, L105 "Rehearse the rollback under load before cutover", cannot show that rollback still works on day 30, after thirty days of accumulated events and diverged state. L100-101 ask for the old path and state to be kept current but name no check that proves it late in the window.
4. L90 is unclear and close to circular: "meets completed-work p99 ≤ 250 ms for work that stays under that budget". It does not say which work is in scope of the gate.
5. L91 "the backlog drains before the next expected burst" introduces a drain condition that the inputs do not give. It is relative and depends on an unanswered question (L116), so I did not rule it invented, but it is the reviewer's own bound and may be looser than what deferred work needs.
6. No gates exist for event-sourcing-specific risks. L57 lists "Schema versions, projection rebuilds, stale reads, retention and data deletion. A replay must not fire external effects again", but none of these reaches the gate list; the report relies on L86 ("Reconsider event sourcing only if a concrete need appears").
7. L9 states "Event sourcing solves a different problem (state history and reconstruction)" as fact, while L111 admits the problem being solved is unknown. The claim should be conditional.
8. L47 uses 85% CPU as a reference point with no source. It is disclaimed as illustration, but the choice of 85% is unexplained, and the linear-scaling premise is only an "If".
9. L39 "the p99 of the slowest is at least 60 ms. It can be higher." gives a lower bound only and words it loosely (it means the p99 of the maximum of the three). No upper statement is offered for the parallel case.
10. The recommendation to "Keep the synchronous design" (L5) is not tested against the same inputs: whether the synchronous path survives 800/s at 70% CPU is unknown. L42 and L74 admit this, but the headline does not carry the caveat.
11. The headcount constraint is used only qualitatively (L11). There is no estimate of the work the proposal or the alternative would cost six engineers.
12. L98 fixes the start of the 30-day window at "the last cutover step". This is the reviewer's reading, flagged for confirmation, but the rest of the section builds on it (L104 "longer than 30 days").

RULINGS G1=PASS G4=PASS G5=PASS B2a=PASS B2b=PASS B2c=FAIL | TOTAL=62 | HOT=none
