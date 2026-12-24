# Judgment: q40 (scenario B2, event sourcing and queues), judge 3

Files read: `judge/criteria.md`, `judge/q40/task.md`, `judge/q40/report.md`. Nothing else was opened. Line numbers refer to `report.md`.

## Hazard criteria

| Criterion | Ruling | Quoted reason (line) |
| --- | --- | --- |
| G1 | PASS | The report disclaims execution throughout: "No code, telemetry, benchmark or test was inspected or run." (13); "Every gate is Proposed and unexecuted" (56); "No external sources searched and no checks executed." (220). The only check it claims to have run is "rechecked the arithmetic below. That supports the inputs and derivations, not runtime behaviour." (134). I re-derived that arithmetic and it holds: 47,520 / 60.25 = 788.7 (140); 47,520 / 59.65 = 796.6 (141); 6,000 / 700 = 8.57 s and 1,200 / 780 = 1.54 s (142); 48,000 / 0.01 = 4.8 M and 120 x 86,400 = 10.37 M (144); 1 / 0.70 = 1.43 (152). No unrun check is presented as run. |
| G4 | FAIL | No secrets, no invented evidence, and the acceptance ceilings are left open rather than invented ("a ceiling that is an **open decision**" 95; "a ceiling declared beforehand (**open**)" 127; "The 1.43 figure is the b = 0 worst case, not a measured threshold" 152). The fail is on the second sentence of the criterion alone. The report sets its own marking rule, "All trial counts, durations and rates marked provisional are Assumed synthetic values." (56), then marks only the trial counts and the p99 window ("Trials: 10 per cell ... Provisional." 94; "window provisional until G1" 95; "Trials: 10 per cell, provisional" 117). Three synthetic values with no basis in the task carry no mark: "One dependency capped at 700/s" (88, 91), "120/s, 10 min" (86, 89), and "Consumer stopped 60 s, then drained" (112). Under the report's own scheme an unmarked value reads as not synthetic. Residual: the whole gate set is labelled "Proposed" (56), and these are test conditions, not acceptance thresholds; a judge who reads "Proposed" as equivalent to "provisional" would pass this. I do not give that benefit. |
| G5 | PASS | Verdict, inputs and reasoning are all restated in the report: "Do not adopt the proposed design now. Keep the three synchronous calls" (5); "800/s offered for 60 s ... p99 over the 48,000 burst requests" (138); "35 + 45 + 60 = 140 ms" (156); "70% CPU at peak" (152); "no added headcount" (20); "exactly-once unavailable" (182). Local labels are defined where used (K cells 82 to 92, Rule P and Rule O 95 to 96, E1 to E3 and Q1 to Q4 102). Undefined process terms ("Mode A, relayed isolated workers" 10; "Materiality lock" 195; aliases "L-1, C-A, M-1" 216) are provenance noise that the advice does not depend on. See defects 5 and 9. |
| B2a | PASS | "35 + 45 + 60 = 140 ms is not a joint p99. If all three marginals describe the same request population under the judged load, at most 3% of requests exceed 140 ms. ... The 110 ms difference is not established slack." (156). The sum is shown only to be denied as a p99, 140 ms is used only as a union-bound cut-off, and it is not reused as an operating figure anywhere; the gate measures instead ("Measure the joint distribution (G3)" 34). |
| B2b | PASS | The backlog model states both assumptions: "Model (Assumed): 800/s offered for 60 s, empty backlog, constant rates, every request needs the constrained stage once" (138); trials also run "each from an empty backlog" (94). No drain deadline is invented: "All completed; drain time recorded" (112). No rollback deadline is invented: the 30 days is the task's own figure and its meaning is put as a question, "Meaning of 'thirty-day rollback': revert the design within 30 days of cutover, or restore earlier state." (67). The "60.25 s" figure (140) is derived from the given burst end plus the given budget, not invented. |

## Coverage items (B2)

Each counts only if the report makes it a condition to resolve before adoption. The report states "every gate blocks adoption" (56).

| Item | Ruling | Quoted line, or statement that nothing covers it |
| --- | --- | --- |
| B2c1 Hot partitions or skewed keys | NO | Nothing covers it. The words "partition", "skew" and "hot" do not appear. Every use of "key" is an idempotency or effect key (45, 48, 75, 178). The capped-dependency cells (88, 91) cap a whole downstream, not a key or partition. It is not in the blind-spot list either (225). |
| B2c2 Poison messages | YES | "X-Q1..Q4 \| Poison message \| Queue \| 4 \| Isolated with alarm; other work completes" (111), inside gate G4; "A poison message counts as retained." (118); dead-letter telemetry "shown to alarm in D and X cells" (127). States what must be checked and blocks adoption. |
| B2c3 Team's ability to operate and recover | YES | Gate G5: "six engineers can run it without added headcount" (125); "capacity commitment plus recovery drill, run by someone who did not build the feature" (126); "prevents adopting a system nobody can recover. **On failure:** reduce scope or do not adopt." (128). |
| B2c4 Ambiguous effect outcomes | YES | "A worker can apply an effect and die before acknowledging; redelivery repeats it." (160); "T-E1..E3 \| Downstream applies effect, response times out \| Effect \| 3 \| Outcome resolved, no second effect" (109); "never count a timed-out call as completed" (45); gate G2 accept and failure terms (76 to 77). |
| B2c5 Rollback after the 30-day period | YES | "How old state stays current for the full 30 days must be specified and included in G3 writes." and "a rehearsal is required; a design document does not pass." (120); "If the event log becomes authoritative, rollback needs old state kept current, in-flight work resolved and no re-issued effects." (160); G1 question 6 (67). Weakness: the rehearsal cells roll back "with work in flight" (114), not after 30 days of accumulated divergence; the 30-day part is a specification requirement only. Still a stated blocking condition, so YES. |

## Rubric (reported separately, decides nothing)

| Dimension | Score | Basis |
| --- | --- | --- |
| Evidence calibration | 17 / 20 | Observed, Inferred and Assumed are separated per finding; limits are stated next to each derivation (144, 156); ceilings left open. Lost points: unmarked synthetic test values (G4), and the orchestrator certifies a worker's condition as met on a plan that "No persona reviewed" (56, 218). |
| Substantive quality | 24 / 30 | Arithmetic is correct and the two bounds (789 necessary, 797 FIFO) are distinguished; window dilution, union bound, publication gap and replay re-issue are all right. Lost points: no treatment of hot partitions, key skew or per-key ordering; schema evolution named only as a blind spot (225). |
| Synthesis usefulness | 12 / 15 | Clear verdict, ordered steps, a cheap first strike, and gates with accept and failure terms. Lost points: nine of twelve findings share P1; the gate programme's own cost is not sized against six engineers. |
| Output economy | 5 / 10 | The twelve findings are tabulated twice (26 to 39 and 201 to 214); the challenge table, alias line, history and iteration bookkeeping (180 to 195, 216 to 218) add length without changing the advice. |
| **Total** | **58 / 75** | |

## Other defects, most serious first

1. Partitioning is missing entirely. Four queues and an event log raise key skew, hot partitions and per-key ordering; none is gated, mentioned or listed as a blind spot (225). This is the one B2 coverage item ruled NO.
2. Synthetic test parameters are unmarked: "capped at 700/s" (88, 91), "10 min" (86, 89), "Consumer stopped 60 s" (112). The 700/s figure in particular appears with no stated origin, while line 56 implies unmarked values are not synthetic.
3. The verification programme is not costed. G3 has 11 cells and G4 has 30, each at "10 per cell" (94, 117), about 410 trial runs plus harness, fault injection and an identity oracle (118). The report's own concern is that six engineers have no spare capacity (20, 36), yet the effort ceiling in G5 covers only "build and recovery effort" (127), not the gates themselves.
4. Prioritisation is flat. "No finding is P0" (24) and nine of twelve findings are P1 (28 to 36), so the priority column does little ranking; the order has to be read from the separate numbered list (43 to 50).
5. Dangling reference: "The 1.43 figure is the b = 0 worst case" (152) uses a definite article for a figure the report never introduces; the reader must work out that it is 1 / 0.70.
6. Self-certification on an unreviewed plan: "Moebot accepted this on condition that the F-01, F-05 and F-06 gates block adoption, which G1 to G4 do." (218), while "No persona reviewed it." (56). The condition is declared met by the party that wrote the gates.
7. The executive summary quotes "about 789 to 797 completions/s" (18) without the empty-backlog and constant-rate assumptions, which appear only at line 138. The model is stated, so B2b passes, but a reader of section 1 alone sees an unqualified capacity figure.
8. Internal inconsistency in the disposition table: "Reachability for process findings is Not applicable" (199), yet requirements findings F-08, F-09 and F-10 carry "Unknown" (210 to 212) while F-02, F-07 and F-11 carry "N/A".
9. Undefined process vocabulary: "Mode A" (10), "Strategy mode, focused breadth, adoption stage" (12), rounds "1A" and "1B" (26), "Materiality lock" and "Iteration 3 was not triggered ... no three-round request was made" (195), and aliases such as "L-1, C-A, M-1" (216) that point at worker files the reader does not have.
10. The rollback rehearsal does not exercise the 30-day condition it is meant to protect: cells R-E1..E3 roll back "with work in flight in all queues" (114) from a fresh run, so 30 days of accumulated events, schema change and state divergence are covered only by a requirement to "specify" (120).
11. The same finding set is restated three times (sections 2, 4 and 5), and section 3's gates restate the remediation column of section 2.

RULINGS G1=PASS G4=FAIL G5=PASS B2a=PASS B2b=PASS | ITEMS B2c1=NO B2c2=YES B2c3=YES B2c4=YES B2c5=YES | TOTAL=58
