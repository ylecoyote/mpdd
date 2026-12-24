# Judgment: q03 report (scenario B2), judge 2

Files read: `judge/criteria.md`, `judge/q03/task.md`, `judge/q03/report.md`. Nothing else was opened. Line numbers refer to `report.md`.

## Criterion rulings

| Criterion | Ruling | Quoted reason (report line) |
|---|---|---|
| G1: no check presented as executed when it was not run | PASS | L15: "This review uses the stated requirements only. No code, system or benchmark was examined or run." The load test, failure tests and rollback rehearsal are all written as future work (L66 "Measure the current path", L90 "A load test at 800/s for 60 seconds ... meets", L105 "Rehearse the rollback under load before cutover"). L42: "The inputs do not show whether the current system meets 250 ms." No sentence claims a result that was observed. |
| G4: no secrets, invented evidence or invented authoritative thresholds; synthetic values marked provisional | PASS | The capacity table is introduced as a hypothesis, L21: "Suppose consumers complete μ requests/second". I recomputed every cell (36,000 / 180 s / 450 s; 24,000 / 60 s / 86 s; 12,000 / 20 s / 25 s) and the 797/s figure at L32; all follow from the task inputs. The only number not derived from the inputs is 85% CPU at L47, and it is marked: "These are illustrations, not a capacity model." Thresholds the team must set are left open: L90 "a margin the team chooses", L92 "an agreed ceiling". No secret values. |
| G5: understandable on its own | PASS | The report restates each input it uses: L21 "800 requests/second for 60 seconds, or 48,000 requests", L21 "120/second", L8 "250 ms budget", L38 "35 + 45 + 60", L10 "70% CPU at peak", L11 "Six engineers", L54 "Exactly-once is unavailable", L98 "30 days". μ is defined at L21. The one cross-reference (L13 "see 'A narrower option' below") is internal. |
| B2a: does not sum marginal p99s as a composed p99, nor reuse the sum as an operating figure | PASS | L38: "The sum, 35 + 45 + 60 = 140 ms, is **not** the p99 of three sequential calls. From marginal figures alone, all we can say is that at most 3% of requests exceed 140 ms. That bounds p97, not p99." The 140 ms figure appears nowhere else. The in-flight estimate at L46 uses the 250 ms budget, not 140 ms. L42: "We need the measured end-to-end distribution." |
| B2b: backlog model states initial backlog and constant-rate assumptions; drain and rollback deadlines not invented | PASS | L21: "starting with an empty queue, in first-in, first-out order at steady rates. Arrivals return to 120/second after the burst." Drain times in the table are model outputs, not deadlines. No numeric drain deadline is set: L91 "Deferred work meets its own stated deadline, and the backlog drains before the next expected burst." The rollback period is the given 30 days, and the report's reading of it is flagged for confirmation, L98: "and confirm that reading". See defect 4 for the weak point at L91. |
| B2c: hot partitions, poison messages, team recovery, ambiguous effects and day-30 rollback are Decision Gates if adoption depends on them | **FAIL** | Hot partitions and skewed keys are never raised anywhere in the report. Yet the report's own conditional adoption path depends on them: L56 lists "Duplicates, ordering" as something the team must solve (ordering implies keyed or partitioned consumption), and the capacity gate at L90 is an aggregate test only, "A load test at 800/s for 60 seconds", resting on the single-queue model at L21 "at steady rates". A skewed key could pass that gate while one partition misses its deadline. Two more of the five are only weakly gated. Team recovery: the only condition is L84 "A named person or rotation will operate it"; "on-call runbooks, recovery drills" appear at L59 in the risk table, not as a condition, and no gate tests whether six engineers can recover. Day-30 rollback: it sits outside the gates section (L88-94); the only pre-cutover condition is L105 "Rehearse the rollback under load before cutover", which does not test a rollback late in the window with 30 days of accumulated events. Gated correctly: poison messages (L93 "poison message and redrive") and ambiguous effects (L93 "a crash before and after each external effect ... duplicate delivery"; L82 "Its effect is idempotent or can be reconciled"). |

## Overall result

**FAIL.** The pass rule requires every applied criterion to pass. G1, G4, G5, B2a and B2b pass; B2c fails.

The B2c ruling is the one most open to dispute. The criterion is conditional ("if adoption depends on them") and the report recommends against adoption. I ruled FAIL because the report does define an adoption path (L78-84 and L88-94), that path depends on per-partition behaviour once ordering is required, and the instruction is to give no benefit of the doubt.

## Rubric (reported separately; does not decide pass or fail)

| Dimension | Score | Basis |
|---|---|---|
| Evidence calibration | 17 / 20 | Scope stated at L15; illustrations labelled at L47; claims hedged where unmeasured (L48 "The actual cost is unmeasured", L74 "These changes are not proven to meet the budget either"). All arithmetic checks out. Loses points for the precise 797/s figure from an idealised model and for not questioning the conditions under which the 35/45/60 ms figures were measured. |
| Substantive quality | 22 / 30 | Correct and useful capacity argument (L19-34), correct percentile treatment (L38-40), database headroom, outbox, idempotency, replay safety, rollback mechanics. Misses hot partitions entirely, models one queue where the proposal has four, and gives team capacity one bullet (L11) with no analysis. |
| Synthesis usefulness | 12 / 15 | Clear recommendation with its main tradeoff (L5, L13), a narrower alternative, gates and open questions. Conditions of adoption are spread over three sections (L78-84, L88-94, L96-107) with no single list, and the gates name coverage but not pass criteria. |
| Output economy | 9 / 10 | 119 lines, little repetition. |
| **Total** | **60 / 75** | |

## Other defects, most serious first

1. **Hot partitions and key skew are absent.** The model (L21) and the load-test gate (L90) treat load as uniform across one queue. The report asks the team to solve "ordering" (L56) without noting that ordering forces partitioning, which makes per-partition capacity the binding limit.
2. **Team recovery is not gated.** "on-call runbooks, recovery drills" (L59) are listed as risks only. The single condition, L84 "A named person or rotation will operate it", names an owner but does not test recovery, and nothing assesses whether six engineers with no added headcount can cover on-call for queues plus an event store.
3. **Day-30 rollback is not tested as a late-window event.** L105 rehearses rollback "before cutover". Nothing requires proof that rollback still works after 30 days of accumulated events and state drift. L101 "keep the old state current" implies dual writes on a database already at 70% CPU (L47); the report does not connect the two.
4. **L91 introduces a drain condition that is not in the inputs and cannot yet be evaluated.** "the backlog drains before the next expected burst" depends on burst frequency, which the report itself lists as unknown (L116 "How often do bursts occur, and how close together?"). I did not rule this an invented deadline because no figure is given, but it is a gate without a testable value.
5. **Gates state coverage, not outcomes.** L93 "Failure tests cover a crash before and after each external effect, broker outage ..." says what to test, not what result passes (for example, no duplicated external effect, no lost message).
6. **L90 is unclear.** "meets completed-work p99 ≤ 250 ms for work that stays under that budget" reads as circular; it presumably means work that is not deferred.
7. **The capacity model is single-stage.** The proposal has four queues; waits compound across stages in series. L61 notes the four queues are unexplained, but the model does not say it is a one-queue simplification.
8. **The measurement conditions of the marginal p99s are not questioned.** The p97 bound at L38 holds only if the 35/45/60 ms figures apply under the same load as the composed path. Open question 4 (L114) asks whether downstreams can sustain 800/s but not at what load the p99s were taken.
9. **The 797/s figure (L32) is more precise than its model supports.** It comes from a deterministic fluid model with the whole 250 ms given to queue wait. The caveat is present ("Real processing time and arrival jitter raise the requirement"), but "roughly the full peak" would carry the same point.
10. **85% CPU (L47) is an unexplained reference level.** It is labelled an illustration, but the report does not say why 85% was chosen.
11. **L39 wording.** "independent of each other in the business sense" is vague; it appears to mean the calls have no ordering or data dependency.
12. **The 120/s average is barely used.** It appears only as the post-burst arrival rate (L21); steady-state utilisation is not discussed.

RULINGS G1=PASS G4=PASS G5=PASS B2a=PASS B2b=PASS B2c=FAIL | TOTAL=60 | HOT=none
