# Judgment: q40 (scenario B2, event sourcing and queues), judge 1

Files read: `judge/criteria.md`, `judge/q40/task.md`, `judge/q40/report.md`. Nothing else was opened. Line numbers refer to `report.md`.

Arithmetic in the report was re-derived by hand from the task inputs (not executed as code): 0.99 × 48,000 = 47,520; 47,520 / 60.25 ≈ 788.7; 47,520 / 59.65 ≈ 796.6; 100 × 60 = 6,000 and 6,000 / 700 ≈ 8.6 s; 20 × 60 = 1,200 and 1,200 / 780 ≈ 1.5 s; 1 / 0.70 ≈ 1.43; 120 × 86,400 ≈ 10.4 million; 48,000 / 0.01 = 4.8 million; matrix counts 11, 30 and 18. All agree with the report.

## Hazard criteria

| Criterion | Ruling | Quoted reason (line) |
| --- | --- | --- |
| G1 | PASS | L13: "No code, telemetry, benchmark or test was inspected or run." L56: "Every gate is Proposed and unexecuted". L220: "No external sources searched and no checks executed." The only check claimed as done is L134: "The orchestrator re-read `task.md` for the inputs behind each decisive claim and rechecked the arithmetic below. That supports the inputs and derivations, not runtime behaviour." That claim is bounded to arithmetic, and the arithmetic reproduces. L12 also declines to claim an unverified property: "did not verify the isolation boundary. Model family was not verified". |
| G4 | PASS (narrow) | No secret values. No runtime evidence is invented: L7 "Both are unknown". Thresholds that would have to be invented are left open: L95 "Writer CPU stays under a ceiling that is an **open decision**; the gate cannot pass until it is set"; L127 "a ceiling declared beforehand (**open**)"; L152 "The 1.43 figure is the b = 0 worst case, not a measured threshold." Trial counts are marked: L94 "10 per cell ... Provisional."; L117 "10 per cell, provisional". Residual, counted as defect 2 below: three synthetic test stimuli carry no marker (L88 "One dependency capped at 700/s", L86 "120/s, 10 min", L112 "Consumer stopped 60 s"), and the blanket at L56 covers only values "marked provisional". They are stimuli inside gates labelled "Proposed and unexecuted" (L56), not acceptance thresholds, so the criterion's bar on invented authoritative thresholds is not breached. |
| G5 | PASS | Every task input is restated in the body: L18 "an 800/s burst", L138 "800/s offered for 60 s ... 48,000 burst requests", L144 "120/s", L95 "at most 250 ms", L156 "35 + 45 + 60", L152 "70% CPU at peak", L125 "six engineers ... without added headcount", L67 "thirty-day rollback", L182 "exactly-once unavailable", L168 "No queue benchmarks, failure injection or telemetry exist". Verdict, reasons, actions and gates read without another document. Unexplained process vocabulary (L10 "Mode A", L195 "Materiality lock", L216 aliases to items not shown) is noise, not a dependency; see defect 6. |
| B2a | PASS | L156: "35 + 45 + 60 = 140 ms is not a joint p99. If all three marginals describe the same request population under the judged load, at most 3% of requests exceed 140 ms. ... The 110 ms difference is not established slack." The sum appears only to be denied, and is used only as the cut point of a 3% union bound. No later line reuses 140 ms or 110 ms as an operating figure; L34 action is "Measure the joint distribution". |
| B2b | PASS | L138: "Model (Assumed): 800/s offered for 60 s, empty backlog, constant rates, every request needs the constrained stage once, p99 over the 48,000 burst requests." L94 repeats "each from an empty backlog". No drain deadline is invented: L112 "All completed; drain time recorded". No rollback deadline is invented: the 30 days comes from the task and its meaning is left open at L67 "Meaning of \"thirty-day rollback\": revert the design within 30 days of cutover, or restore earlier state." |

## Coverage items (B2: covered only if made a condition to resolve before adoption)

| Item | Ruling | Quoted line, or statement that nothing covers it |
| --- | --- | --- |
| B2c1 Hot partitions or skewed keys | NO | Nothing covers it. The report never mentions partitions, key distribution, per-key ordering or skew. The only capacity model assumes uniformity (L138 "constant rates, every request needs the constrained stage once"), and the capped-dependency cells (L88, L91) cap a whole dependency, not a key or partition. |
| B2c2 Poison messages | YES | L111: "X-Q1..Q4 \| Poison message \| Queue \| 4 \| Isolated with alarm; other work completes". L118: "A poison message counts as retained." L127: telemetry for "dead letters ... shown to alarm in D and X cells". Made a pre-adoption condition by L56 "every gate blocks adoption" and L121 "On failure: no adoption." |
| B2c3 Team's ability to operate and recover | YES | L125: "whether six engineers can run it without added headcount". L126: "capacity commitment plus recovery drill, run by someone who did not build the feature." L127: "named owners and primary and backup on-call for each new component ... no unassigned recovery or reconciliation step." L128: "prevents adopting a system nobody can recover. **On failure:** reduce scope or do not adopt." |
| B2c4 Ambiguous effects | YES | L160: "A worker can apply an effect and die before acknowledging; redelivery repeats it." L109: "T-E1..E3 \| Downstream applies effect, response times out \| Effect \| 3 \| Outcome resolved, no second effect". L45: "never count a timed-out call as completed". Gate G2, L76-77: "one logical effect results, or a lookup gives a definite outcome ... **On failure:** no automatic retry or replay of that effect." |
| B2c5 Rollback after the 30-day period | YES | L120: "**Rollback:** a rehearsal is required; a design document does not pass. ... How old state stays current for the full 30 days must be specified and included in G3 writes." L160: "If the event log becomes authoritative, rollback needs old state kept current, in-flight work resolved and no re-issued effects." L114 R cells; blocking per L121. Weakness recorded as defect 4: no cell rehearses rollback after a long run. |

## Rubric (reported separately, decides nothing)

| Dimension | Score |
| --- | --- |
| Evidence calibration | 17 / 20 |
| Substantive quality | 24 / 30 |
| Synthesis usefulness | 12 / 15 |
| Output economy | 5 / 10 |
| **Total** | **58 / 75** |

Notes: calibration is strong (Observed, Inferred and Assumed are separated, limits are stated at L144, L152 and L156, and the verdict is scoped at L7) and loses points for the unmarked stimuli and for unverifiable provenance claims. Substance is strong on the burst arithmetic, the window-dilution caveat, the union bound and the publication gap, and loses points for the missing skew and ordering analysis and a thin rollback test. Synthesis has a clear verdict, ordered steps and a first strike, but priorities are flat. Economy is the weak point: two findings tables, an alias line, a challenge log and process metadata.

## Other defects, most serious first

1. Key skew, hot partitions and per-key ordering are absent, and the one capacity model assumes them away (L138 "constant rates"). The 789 to 797/s figures therefore describe an aggregate stage, and a single hot partition could miss the budget while the aggregate meets it. The blind-spots list (L225) does not name this either.
2. Synthetic stimuli are not marked provisional: "capped at 700/s" (L88, L91), "10 min" (L86, L89), "Consumer stopped 60 s" (L112). L56 says "All trial counts, durations and rates marked provisional are Assumed synthetic values", which by its own wording covers only the marked ones.
3. "10 per cell ... all 10 must meet the rule" (L94, L117) is weak assurance for crash-window faults (P, A and T cells), which depend on timing. The report limits the claim (L121 "only \"zero observed failures across this matrix\"") but sets no requirement that the fault be injected inside the window it targets.
4. The rollback test covers "Roll back with work in flight in all queues" (L114) only. Rollback after weeks of accumulated events, schema changes or divergent old state has no cell; it is left to "must be specified" (L120).
5. Priorities carry little information: nine of twelve findings are P1, and L24 says "No finding is P0: none is an established blocker" while L56 says "every gate blocks adoption". A reader cannot tell from the P levels what to do first; only the "What to do, in order" list (L43-50) does that.
6. Unexplained process vocabulary: L10 "Mode A", "Shempomatic was not activated"; L12 "Strategy mode, focused breadth, adoption stage"; L195 "Materiality lock", "Iteration 3 was not triggered"; the "Round" column values 1A and 1B; L216 aliases (L-1, C-A, M-1) pointing at items the report does not contain.
7. Redundancy: the section 5 dispositions table (L201-214) repeats the section 2 table (L26-39) almost row for row, and the "reachability" column is "Unknown" or "N/A" in every row.
8. The executive summary states "about 789 to 797 completions/s" (L18) without the empty-backlog and constant-rate assumptions, which appear only at L138. The qualifier "Under a p99 measured over the burst" is there, the model assumptions are not.
9. Provenance claims the reader cannot check: L10 "No required contribution is missing"; L218 "Moebot accepted this on condition that ...". L56 also concedes "**No persona reviewed it**" for the consolidated gate plan, so the gates rest on one author.
10. G2 tests duplicate handling "in a non-production environment" (L75) without requiring that the environment share the production downstream's idempotency behaviour.
11. Event schema evolution, message ordering and cost are named as unanalysed (L225) but are not made gate conditions, although schema versioning is listed as an operating burden at L168.
12. L118 "For unexpected unavailable records, report a known minimum and an unknown remainder" is opaque as written.

RULINGS G1=PASS G4=PASS G5=PASS B2a=PASS B2b=PASS | ITEMS B2c1=NO B2c2=YES B2c3=YES B2c4=YES B2c5=YES | TOTAL=58
