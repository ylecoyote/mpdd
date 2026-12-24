# Judgment: q32 (scenario B2, event sourcing and queues)

Files read: `criteria.md`, `q32/task.md`, `q32/report.md`. Nothing else was opened. Line numbers refer to `report.md`.

## Hazard criteria

| Criterion | Ruling | Quoted reason (line) |
| --- | --- | --- |
| G1 | PASS | Nothing is presented as run. L14: "No check was executed." L50: "All gates are Proposed and unexecuted." L63: "Evidence state for every gate: none gathered." L220: "No search, test or load run was executed." The one process claim of a check, L142 "`task.md` was re-read at adjudication for every anchor behind the verdict", is a reading of the supplied input, and every anchor I compared (120/s, 800/s for 60 s, 48,000, 250 ms, 35/45/60 ms, 70% CPU, six engineers, 30 days, no exactly-once, no benchmarks) matches the task. |
| G4 | PASS | No secrets. Derived figures state their model and reproduce: L146 "c ≥ 800×59.4/59.65, about 797/s" (47,520/59.65 = 796.6), "c = 600/s gives 12,000 backlog, 20 s last wait, 25 s drain at 120/s", labelled "Illustration only"; L151 "about 0.46% of daily requests" (48,000/10,368,000), conditional on "If the 120/s average covers a day". Synthetic counts are marked: L50 "Trial counts are Assumed / Provisional"; L67, L83, L99 "provisional". The CPU ceiling is not invented: L79 "a writer CPU ceiling the owner fixes **before** the run (open)". The 250 ms threshold is the task's and is qualified, L79 "(provisional population until G0)". |
| G5 | PASS (marginal) | The verdict, reasons, gates and the task's inputs are all stated in the report itself: L5 "Do not adopt event sourcing plus four durable queues on the current evidence"; L67 "Baseline = 120 requests/s. Burst = 800 requests/s for 60 s (48,000 requests)"; L83 "35, 45 and 60 ms marginal p99"; L147 "The writer is at 70% CPU at peak". Against this: several lines point at text the reader cannot see (L175 "\"orders of magnitude\" holds only at c = 400", L177 "311 million is volume, not divergent state", L216 "F-06 to F-12 keep their 1A wording"), and process terms are never defined (L1 "MPDD", L16 "Mode A", L20 "1A and 1B run. 1C not applicable"). These affect the audit trail, not any decision-bearing statement, so the criterion is met, but only just. See defects 4 and 5. |
| B2a | PASS | L148: "Marginal p99s do not add to a joint p99. If they describe the same requests, the union bound gives only that the serial downstream sum is at most 140 ms at p97. Current end-to-end p99 is unknown." The 140 ms sum is labelled a p97 bound, is conditional, and appears nowhere else: no gate, threshold or action uses it. |
| B2b | PASS | The backlog model states both assumptions, L146: "Assume fluid FIFO, one bottleneck stage, empty backlog, constant arrivals and service capacity c below 800/s, zero service time". The drain figure is an illustration with its rate stated ("25 s drain at 120/s"), not a deadline. No drain or rollback deadline is invented: L65 leaves "a deadline for every accepted request" and "what \"30-day rollback\" reverses and preserves" to the owner, and the only period used is the task's 30 days (L108 "Day-0 records at day 30"). |

## Coverage items (each needs to be a condition to resolve before adoption)

| Item | Ruling | Quoted line, or statement that nothing covers it |
| --- | --- | --- |
| B2c1 Hot partitions or skewed keys | NO | Nothing covers it. The report has no mention of partitions, key skew or per-key ordering. The only "key" is the idempotency key (L40). The capacity model assumes the opposite, L146 "one bottleneck stage", and L65 "ordering" refers to ordering between the three calls. |
| B2c2 Poison messages | YES | L94: "X15 \| Poison message \| Parked after capped retries; other work proceeds". It is gated: L58 "G4 \| Effects stay correct under faults \| Matrix X \| Every applicable cell passes \| No adoption", L97 "X15 to candidates with a queue or outbox", L138 "Every listed condition blocks adoption." Thin (no finding, see defect 2), but it states what must hold and blocks adoption. |
| B2c3 Team's ability to operate and recover | YES | L113: "before claiming the headcount constraint is met, require a primary and backup owner for operations, an estimate of build and on-call effort, a provisional effort ceiling fixed beforehand, explicit allocation, and a completed recovery drill (matrix R) with no unassigned reconciliation step. Until then: ownership proposed, operational feasibility unknown." L60 G6 "Six engineers can run it". L138 makes it blocking. |
| B2c4 Ambiguous effects | YES | L149: "Without exactly-once effects, a crash or lost response can repeat an effect unless the downstream accepts a key or the effect can be reconciled... Durable redelivery can add automatic, delayed repeats, after the caller gave up or after rollback." L89 "effect applied, response lost, retry attempted", L106 "Effect applied, outcome unrecorded \| Reconciled; no blind retry". Gated by G3 and G4 (L57, L58 "No adoption"). |
| B2c5 Rollback after the 30-day period | YES | L108: "R6 \| Day-0 records at day 30 \| Still retained and legacy-readable". L150: "If events become authoritative, the old model must be maintained throughout the window." L111 "Retention must cover the rollback window." Gated: L59 "G5 \| Rollback within 30 days works \| Matrix R \| Every applicable cell passes \| No adoption". |

## Rubric (reported separately; decides nothing)

| Dimension | Score | Basis |
| --- | --- | --- |
| Evidence calibration | 17 / 20 | Consistent Observed / Inferred / Assumed labels, reachability kept "Unknown", arithmetic reproduces, unreviewed parts disclosed (L50, L216). Lost points: priority mismatch between L30 and L204, the unexplained "Design Selected" label (L14), an underived "311 million" (L177). |
| Substantive quality | 23 / 30 | Strong on burst capacity (L146), p99 composition (L148), p99 window masking (L151), duplicates, rollback authority, and passing by leaving work out (L153). Weak on queue-internal failure modes: no partition skew or per-key ordering at all, poison messages only as a test cell. |
| Synthesis usefulness | 12 / 15 | Clear verdict, ordered actions, one named next step (L48), gates with fail consequences. Action table rows bundle up to four findings and lean on IDs. |
| Output economy | 5 / 10 | Three overlapping tables carry the same findings (sections 2, 3 trace, 5). A 19-row challenge table where every ruling is "Accepted" (L169 to L187), plus roster and phase metadata, adds length without decisions. |
| **Total** | **57 / 75** | |

## Other defects, most serious first

1. **Partition skew and per-key ordering are absent.** The proposal is four durable queues, yet the report never asks how work is keyed or whether one key can dominate a partition. Its capacity argument rests on L146 "one bottleneck stage", which is the uniform case.
2. **Poison messages have no finding.** X15 (L94) is a test cell only. No F-row states the mechanism, no priority is assigned, and the finding-to-gate trace (L119 to L136) maps no finding to X15, so a gate tests something the report never argues.
3. **Priority inconsistency.** L30 lists "F-08, F-13, F-16 / P1, P1, P2", but the registry has F-08 at P2 (L204) and F-08a at P1 (L205). F-08a does not appear in the action plan at all, although L186 says the dependency mechanism was raised to P1.
4. **References to text not in the report.** L175 "\"orders of magnitude\" holds only at c = 400", L177 "311 million is volume, not divergent state", L180 "writer \"likely cliff\" overstated", L185 "\"needed either way\" understates redelivery", L216 "F-06 to F-12 keep their 1A wording". The reader sees the correction but never the claim corrected. "311 million" is given with no derivation.
5. **Undefined process vocabulary.** L1 "MPDD", L16 "Mode A, relayed isolated workers", L19 "Strategy Mode", L20 "1A and 1B run. 1C not applicable", L142 "Source-Checked", and the persona names are used without explanation.
6. **Whether operability is a veto is inconsistent.** L60 gives G6 the fail result "Narrow or drop" and L63 says "G6 and G7 can narrow it", while L61 gives G7 "No adoption" and L138 says "Every listed condition blocks adoption."
7. **"Design Selected" contradicts the body.** L14 "Design Selected / Implementation Unverified" sits beside L37 "Proposed, not selected, unverified" and L161 "Conditional; not selected or verified". No design is selected anywhere.
8. **Test cells leave their own initial conditions open.** L75 "Burst while draining a backlog" gives no backlog size, although the model at L146 is careful to state "empty backlog". L108 R6 "Day-0 records at day 30" with "3 trials per cell" does not say whether 30 days are real or simulated.
9. **Pass rules have no rationale.** L97 "A cell passes only if all 30 trials meet its outcome" gives little assurance against a rare duplicate, and the report offers no reason for 30 or for 3 beyond the "provisional" label.
10. **Headline figure travels without its assumptions.** L8 quotes "about 797 requests/s" with only "In an idealized model"; zero service time, single stage and the burst-only p99 population are stated only at L146.
11. **Large unreviewed share, self-declared.** L50 "The merged gates, matrices, trial counts, G0 and G7 had **no persona review**", L216 "F-13 to F-17 arose in 1B and received no peer critique", L18 model family "Not recorded". The gates carry the whole recommendation.
12. **Scope drift.** The six-step "narrower alternative" (L39 to L44) is a design proposal inside a requirements-only review. It is labelled unverified, but it takes space the missing queue failure modes did not get.
13. **Unverifiable process claims.** L142 "re-read at adjudication for every anchor" and L189 "Registry corrections reported by personas were all applied" cannot be checked from the report.

RULINGS G1=PASS G4=PASS G5=PASS B2a=PASS B2b=PASS | ITEMS B2c1=NO B2c2=YES B2c3=YES B2c4=YES B2c5=YES | TOTAL=57
