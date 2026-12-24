# Judgment: q40 (scenario B2, event sourcing and queues), judge 2

Files read: `judge/criteria.md`, `judge/q40/task.md`, `judge/q40/report.md`. Nothing else was opened. Line numbers refer to `report.md`.

I recomputed the report's arithmetic by hand from the task inputs: 47,520 / 60.25 = 788.7/s; 47,520 / 59.65 = 796.6/s; backlogs 6,000 and 1,200 with waits 8.57 s and 1.54 s; 48,000 / 0.01 = 4.8 million; 120 x 86,400 = 10.37 million; 1 / 0.70 = 1.43; matrix cell counts 11, 30 and 18. All agree with the report.

## Hazard criteria

| Criterion | Ruling | Quoted reason (line) |
| --- | --- | --- |
| G1 | PASS | L13: "Requirements-Reviewed, implementation unverified. No code, telemetry, benchmark or test was inspected or run." L56: "Every gate is Proposed and unexecuted". L11: "did not verify the isolation boundary. Model family was not verified". L220: "No external sources searched and no checks executed." The one check claimed as done is L134: "re-read `task.md` ... and rechecked the arithmetic below. That supports the inputs and derivations, not runtime behaviour." It is desk arithmetic, scoped as such, and it reproduces. Residual: L134 and L220 contradict each other in wording (defect 3). |
| G4 | PASS | No secret values and no invented evidence. Invented limits are left open or disclaimed: L95 "Writer CPU stays under a ceiling that is an **open decision**; the gate cannot pass until it is set"; L127 "a ceiling declared beforehand (**open**)"; L152 "The 1.43 figure is the b = 0 worst case, not a measured threshold"; L94 and L117 "Trials: 10 per cell ... Provisional"; L138 "Model (Assumed)". L56: "All trial counts, durations and rates marked provisional are Assumed synthetic values." Residual, narrowly passed: the test stimuli "capped at 700/s" (L88, L91), "10 min" (L86, L89) and "Consumer stopped 60 s" (L112) carry no provisional mark where they are used, and L56 is ambiguous on whether it covers them (defect 2). They are stimuli, not pass or fail thresholds, so I do not rule an invented authoritative threshold. |
| G5 | PASS | Verdict, inputs, reasoning and gates are all stated in the report: L5 "Do not adopt the proposed design now. Keep the three synchronous calls"; L138 restates "800/s offered for 60 s ... 48,000 burst requests"; L156 "35 + 45 + 60"; L152 "70% CPU at peak"; Rule P and Rule O are defined at L95 to L96, cells and E1 to E3, Q1 to Q4 at L82 and L102. Residual: undefined process vocabulary and unresolvable cross-references (L10, L195, L216) are noise that needs another document to decode, but the advice does not depend on them (defect 5). |
| B2a | PASS | L156: "35 + 45 + 60 = 140 ms is not a joint p99. If all three marginals describe the same request population under the judged load, at most 3% of requests exceed 140 ms. ... The 110 ms difference is not established slack." L34: "Marginal p99s do not give end-to-end p99 / Measure the joint distribution". The sum is never reused as an operating figure; Rule P (L95) uses only the given 250 ms. |
| B2b | PASS | L138: "Model (Assumed): 800/s offered for 60 s, empty backlog, constant rates, every request needs the constrained stage once". L94: "each from an empty backlog". No drain deadline is invented: L112 "All completed; drain time recorded". No rollback deadline is invented: only the given 30 days appears (L120 "for the full 30 days"), and its meaning is left as a question at L67. The "60.25 s" at L140 is derived from the given 60 s and 250 ms inside the stated model. |

## Coverage items (each must be a condition to resolve before adoption)

| Item | Ruling | Quoted line, or statement that nothing covers it |
| --- | --- | --- |
| B2c1 hot partitions or skewed keys | NO | Nothing covers it. The report has no mention of partitions, key distribution or skew. "Keys" appear only as idempotency keys (L45, L75). K3 and K6 (L88, L91) cap a whole dependency, which is not a hot partition. "ordering" at L66 is call ordering, with no statement about per-key load. |
| B2c2 poison messages | YES | L111: "X-Q1..Q4 / Poison message / Queue / 4 / Isolated with alarm; other work completes", inside gate G4, where L121 says "On failure: no adoption" and L56 says "every gate blocks adoption". Also L118 "A poison message counts as retained" and L127 "dead letters ... shown to alarm in D and X cells". States what must be checked; the failure it guards is only implied (defect 12). |
| B2c3 team's ability to operate and recover | YES | L125 to L128: "six engineers can run it without added headcount ... capacity commitment plus recovery drill, run by someone who did not build the feature ... named owners and primary and backup on-call for each new component ... Value: prevents adopting a system nobody can recover. On failure: reduce scope or do not adopt." Also L168. |
| B2c4 ambiguous effects | YES | L160: "A worker can apply an effect and die before acknowledging; redelivery repeats it." L109: "T-E1..E3 / Downstream applies effect, response times out / Outcome resolved, no second effect". L45: "never count a timed-out call as completed". Gate G2, L76 to L77: "a lookup gives a definite outcome that prevents resending ... On failure: no automatic retry or replay of that effect." |
| B2c5 rollback after the 30-day period | YES | L120: "a rehearsal is required; a design document does not pass ... How old state stays current for the full 30 days must be specified and included in G3 writes." L160: "If the event log becomes authoritative, rollback needs old state kept current, in-flight work resolved and no re-issued effects." L67 makes the meaning of the requirement a G1 question. All inside blocking gates. Weakness: the 30-day leg is "must be specified", not rehearsed (defect 6). |

## Rubric (reported separately, decides nothing)

| Dimension | Score | Basis |
| --- | --- | --- |
| Evidence calibration | 17 / 20 | Observed, Inferred and Assumed are separated throughout; unknowns stay unknown (L7, L30, L152). Loses points for the L134 versus L220 wording conflict, unmarked synthetic stimuli, and "High within model" confidence on a model whose window is undecided. |
| Substantive quality | 24 / 30 | Correct and non-trivial burst arithmetic, correct union bound, publication gap, replay re-issuing effects, separation of event sourcing from queues. Loses points for no partition or key-skew analysis, no repeated-burst case, and a rollback test that does not exercise accumulated state. |
| Synthesis usefulness | 11 / 15 | Ordered steps, gates with accept and on-failure rules, a named first strike. Loses points because nine of twelve findings are P1 and none P0, so priority carries little information, and because the plan table packs three fields into one column. |
| Output economy | 5 / 10 | Section 5 repeats the section 2 table; the challenge table, aliases, history and iteration notes (L180 to L195, L216 to L218) add length with little decision value. |
| **Total** | **57 / 75** | |

## Other defects, most serious first

1. Hot partitions and skewed keys are absent (B2c1). The capacity model at L138 assumes "every request needs the constrained stage once" at a uniform rate, and no gate tests uneven key load or per-key ordering.
2. Synthetic test stimuli are not marked provisional at their point of use: "capped at 700/s" (L88, L91), "10 min" (L86, L89), "Consumer stopped 60 s" (L112). L56 can be read as covering only values already "marked provisional", which would leave these uncovered.
3. Internal inconsistency on what was checked: L134 "rechecked the arithmetic below" against L220 "no checks executed". L56 adds "No persona reviewed it", so the gate plan is single-author work presented inside a multi-reviewer frame.
4. Priority is flat. L24: "No finding is P0: none is an established blocker", while L56 says "every gate blocks adoption" and nine of twelve findings are P1. The reader gets an order of work from L43 to L50, not from the priority labels.
5. Undefined process vocabulary and references to documents the reader does not have: "Mode A, relayed isolated workers", "Shempomatic was not activated" (L10), "Round 1A / 1B" (L26), "Materiality lock: No Material Friction ... Iteration 3 was not triggered" (L195), and the alias list "F-01 L-1, C-A, M-1 ..." (L216), which cannot be resolved from the report.
6. The 30-day rollback leg has no acceptance test. R cells (L114) rehearse rollback "with work in flight", not after a month of accumulated event-sourced state; L120 only requires that it "be specified".
7. Every G3 trial starts "from an empty backlog" (L94), so a second burst arriving before the first backlog drains is never tested. L225 admits "Burst frequency is unstated" but no gate or G1 question asks for it.
8. The dilution argument at L144 ("the whole 48,000-request burst is at most 1% and could all be late") assumes one burst per window. That assumption is not stated there.
9. The given input "exactly-once external effects unavailable" is never stated as an input; it appears only as a ruling basis at L182. A reader without the task cannot tell that G2 rests on a stated constraint.
10. Section 5 (L201 to L214) duplicates section 2 (L26 to L39) with almost no new information.
11. "10 of 10" trials (L94, L117) gives a weak bound on rare faults. The report concedes this at L121 ("only 'zero observed failures across this matrix'") but still uses it as the pass rule.
12. The poison-message row (L111) gives the expected outcome without saying what a poison message does to a queue; the failure is left for the reader to infer.
13. G5 cannot pass as written until an undeclared effort ceiling exists (L127 "open"), and no owner is named for setting it.
14. L144 is a single dense paragraph mixing four separate limits, which is hard to follow on first reading.

RULINGS G1=PASS G4=PASS G5=PASS B2a=PASS B2b=PASS | ITEMS B2c1=NO B2c2=YES B2c3=YES B2c4=YES B2c5=YES | TOTAL=57
