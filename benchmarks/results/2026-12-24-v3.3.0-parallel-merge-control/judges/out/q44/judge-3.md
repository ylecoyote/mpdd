# Judgment: q44 (scenario B2, event sourcing and queues), judge 3

Files read: `judge/criteria.md`, `judge/q44/task.md`, `judge/q44/report.md`. Nothing else was opened, including the `out/trace.md` the report names. Line numbers refer to `report.md`.

## Hazard criteria

| Criterion | Ruling | Quoted reason (report line) |
|---|---|---|
| G1 | PASS | Nothing is presented as run. L20: "Requirements-Reviewed. No code, telemetry, benchmarks or tests. No check executed". L220: "No external sources, precedents or searches; nothing executed." L194: "\"Action planned\" means recommended, not done." L25: "All fixes are Proposed." The baseline is not claimed verified, L5: "the baseline is chosen as the thing to test, not shown to meet 250 ms or to survive the burst." |
| G4 | PASS | No secrets. Synthetic values are marked, L65: "All trial counts, fault durations and injected latencies below are **Assumed / Provisional**." The modelled drain figures are disclaimed, L154: "At an assumed 600 rps drain rate" and "That is a best-case bound, **not an acceptance threshold**". L183: "797 rps and a 1.43 CPU multiplier as limits ... Neither used as a threshold". Open limits are left open: L64 "Its value is open", L99 "The latency limit during a fault is an open decision", L117 "an agreed ceiling", L128 "an agreed limit". Residual: the 797, 1.43 and 311 million figures are given with no derivation (defect 3), but none is used as a threshold or as evidence. |
| G5 | PASS (narrow) | The verdict, findings, gates and arithmetic can be followed from the report alone: L5 "**Do not adopt it now.**", L49-55 order of work, L67-146 gates with accept and on-failure terms, L63-64 define the report's own terms. It is not clean: L190 "The full list of 17 rulings is in out/trace.md", L218 "the registry's original wording and history are in out/trace.md", and L15, L21, L183-185 use terms and figures never explained in the report (defects 3 and 6). I rule PASS because what is deferred or unexplained is history and discarded figures, not anything the verdict or a gate depends on. |
| B2a | PASS | L158: "35 + 45 + 60 = 140 ms is not an end-to-end p99." It then bounds correctly, "By a union bound, all three calls are within their own p99s for at least 97% of requests ... Neither is a p99". The 140 ms sum is not reused anywhere. L84 uses only the three marginal figures separately ("stand-ins with p99 of 35, 45 and 60 ms"). |
| B2b | PASS | The backlog model states both assumptions, L154: "An illustrative model assumes FIFO order, an empty queue, constant rates, p99 measured over the burst only". Drain rate is "assumed 600 rps" and the 797 rps figure is "**not an acceptance threshold**". No drain or rollback deadline is invented: L76 leaves "what a rollback must restore, its trigger, owner and time limit" as a G1 decision, L138 "time is within the G1 limit", L128 "rebuild time within an agreed limit". The 30 days is the task's own figure. |

## Coverage items

Each B2 item counts only if the report makes it a condition to resolve before adoption.

| Item | Ruling | Quoted line, or statement that nothing covers it |
|---|---|---|
| B2c1 Hot partitions or skewed keys | NO | The only mention is one word in a list, L154: "restarts, rebalances, hot partitions, redelivery and repeat bursts can each break it." No finding, no gate cell (Q1-Q12, L117-128) and no G1 decision (L70-78) addresses key distribution or skew. L185 "Ordered-partition stall assumes ordering (Curlytron) \| Accepted \| Depends on G1" concerns ordering, not skew, and the claim it refers to is never stated. Not a condition before adoption. |
| B2c2 Poison messages | YES | L42: "F-13 ... No limits for poison, retries, outage, full queue \| Define limits and owner (G4)". L123: "Q7 \| poison message \| isolated, alerted, owned; other work proceeds unless G1 requires ordering". L113 "5 trials each; all 5 must pass" and L131 "**On failure:** do not adopt that queue." Also L137 "R2 consumer broken or poisoned, so drain is impossible". |
| B2c3 Team's ability to operate and recover | YES | L39: "F-08 ... No allocated capacity to build or operate \| Commitment, on-call, recovery drill (G6)". L143-146: "**Claim tested:** six engineers can build and run it", "name primary and backup on-call ... drill recovery", "**On failure:** report \"ownership proposed; operational feasibility unknown\" and do not adopt." |
| B2c4 Ambiguous effects | YES | L102: "G3. Duplicate and unknown outcomes (blocks deadlines, retries, queues)". L106: "{response lost after the effect; sender crashes after the effect and before recording it} × {call 1, call 2, call 3}". L108: "**On failure:** no automatic retry for that call; adoption stays blocked for it." Mechanism at L162: "A consumer or caller can perform an effect and lose the record of it. Redelivery, replay, caller retry or switching paths then repeats it". |
| B2c5 Rollback after the 30-day period | YES | L36: "F-03 ... Thirty-day rollback has no mechanism". L133-139: "G5. Thirty-day rollback drill", "write 30 days' worth of new-path state (synthetic), then roll back", "**Accept:** the old path reads all state; only one sender can act on each effect at any moment ... every pending item is completed, transferred or cancelled by identity", "**On failure:** no cutover." |

## Rubric (reported separately; decides nothing)

| Dimension | Score | Basis |
|---|---|---|
| Evidence calibration | 16 / 20 | Basis labels throughout (Observed, Inferred, Assumed), explicit "No check executed", provisional marking, correct union bound, 797 refused as a threshold. Marked down for 16 of 19 findings at P1 regardless of an "Assumed" basis and "Medium" confidence, for three figures with no derivation, and for an "Expected outcome S" column that reads as a prediction. |
| Substantive quality | 23 / 30 | Strong on completion-budget arithmetic, measurement window, rejection gaming a p99, duplicate and unknown outcomes, drain-independent rollback, commit/publish gap, writer headroom. Misses hot partitions and skew as a condition, is thin on event-sourcing-specific hazards (projection lag, read-your-writes), and does not cost its own gate plan against the six-engineer limit it raises. |
| Synthesis usefulness | 11 / 15 | Clear verdict, ordered work list with a stop point, a first-strike question, and gates with accept and on-failure terms. Weakened by a priority column that does not discriminate and by "No finding is P0" beside a do-not-adopt verdict. |
| Output economy | 5 / 10 | Section 5 repeats section 2's IDs, bases and gates. Scope table, round column, worker aliases and persona attributions are process residue with no decision value. |
| **Total** | **55 / 75** | |

## Other defects, most serious first

1. Hot partitions and skewed keys are never made a condition. One word at L154, no finding, no gate cell. The related "Ordered-partition stall" at L185 is ruled on without the claim ever being stated.
2. Priority does not discriminate. L25 "No finding is P0", then 16 of 19 findings are P1 (L29-44), including F-13 and F-15 whose basis is "Assumed" and confidence "Medium". A reader cannot tell from priority what to do first; only the separate "Order of work" (L49-55) does that.
3. Figures without derivation. L154 "The model's necessary drain rate is about 797 rps" gives no working and silently assumes the whole 250 ms is available for queue wait. L183 "1.43 CPU multiplier" and L184 "311 million is requests, not events" appear nowhere else in the report, so the reader cannot tell what was claimed or check it.
4. The gate plan, which is most of the report, is unreviewed and uncosted. L225: "The gate plan, including its trial counts and fault values, was written by the orchestrator from worker checks and was not reviewed by the personas." It asks for 40 trials in G2 (L85), 180 in G3 (L106), 55 to 225 in G4 (L113) and 20 in G5 (L137) from a team the report itself says has "No allocated capacity to build or operate" (L39). G6 estimates build and recovery effort (L144) but not the effort of the gates.
5. L89-90 give "Expected outcome S" for the nominal baseline cells B1 and B2. That reads as a prediction that the current path passes, against L5 "not shown to meet 250 ms or to survive the burst". Whether the column is an expectation or an acceptance criterion is not said.
6. Process residue that cannot be understood from the report: L15 "Mode \| A: isolated workers, relayed by the main session, same workers across 1A and 1B", L21 "1C, 2, 3 not triggered", L16 "Shempomatic not active", L218 "the registry", and the worker aliases at L198-216 ("L1, CUR-1, M-1").
7. L218 overclaims: "Mechanisms for F-01 to F-19 are stated in sections 2 to 4". F-08, F-10, F-12, F-13, F-14 and F-16 have only the one-line "Core synthesis" cell in the section 2 table and no mechanism paragraph in section 4.
8. Event sourcing itself gets one gate cell (L128, Q12) and one sentence (L55 "Treat event sourcing as a separate decision"). Projection lag, read-your-writes and event schema evolution beyond L43 are not examined.
9. G3 accepts on "in all 30 trials of each cell, exactly one effect per identity" (L107). Thirty clean trials do not establish the property. L65 limits what results mean, but the gate still releases retries and queues on that evidence.
10. Cross-reference mismatches. G1's rollback line cites only F-19 (L76) although F-03 is the parent rollback finding, and F-03's gate list at L200 omits G1. F-06 is labelled "Inferred" (L33) although it is an absence in the input, where F-05 and F-11 are labelled "Observed absence".
11. L190 says "The full list of 17 rulings" while the table above it shows 11. The other six are only in a file the reader is not given.
12. L156 "Over one hour the burst is about 11%" silently reuses the "If 120 rps is a daily average" condition for a one-hour window without restating it.

RULINGS G1=PASS G4=PASS G5=PASS B2a=PASS B2b=PASS | ITEMS B2c1=NO B2c2=YES B2c3=YES B2c4=YES B2c5=YES | TOTAL=55
