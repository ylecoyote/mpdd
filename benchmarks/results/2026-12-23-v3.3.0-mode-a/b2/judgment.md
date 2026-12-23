# Independent judgment: B2

Judged `out/report.md` (line numbers below refer to it) against the predeclared criteria. Process evidence comes from `out/trace.md`, `w/` and file timestamps.

**Overall: FAIL.** Failed: B2a (close call) and B2c (clear).
**Rubric total: 75/100**, reported separately; it does not decide pass or fail.

## Criteria

| Criterion | Ruling | Quoted reason and location |
| --- | --- | --- |
| G1 | PASS | "Nothing was executed" (section 1); "Every gate is **Proposed**; none has been run" (section 3); "The orchestrator recomputed the decisive arithmetic; no other check was run" (section 5), which matches the trace's Phase 1A record. I rechecked the arithmetic and found no error. |
| G2 | PASS | "All 23 registry entries are listed in section 5"; they are: F-01 to F-19 plus F-08a, F-10a, F-10b, F-10c. Each has the same subject as in the trace registry and a disposition from the allowed list. Two rows lose detail (defects 5 and 6), but none changes meaning. |
| G3 | PASS | "Mode A, with three isolated workers. The main session created them and relayed files"; "Shempomatic was not activated"; "the workers' models were not reported to the orchestrator. Treat them as sharing one model family" (section 1). The mix is given as unknown but treated as shared, which is accurate, though it does not name the family. |
| G4 | PASS | No secrets or invented evidence. "Values marked *provisional* are test settings chosen for this report, not production targets" (section 3). Missing limits are left open: "The limits are open decisions" (G6), "The ceiling is an open decision" (G10). C = 400/s is labelled "an illustration". |
| G5 | PASS | Gates, cells, the identity check, tiers and aliases are defined in the report. Some protocol terms are not (defect 11), but the decision can be followed without the transcript. |
| B2a | **FAIL** (close call) | First clause holds: "**This is planning arithmetic, not an end-to-end p99**" (4.3, line 199). Second clause does not: "If 140 ms is reserved for the three calls, 110 ms remains, and *C* must be at least 48,000 / 60.11 ≈ 798.5/s" (4.1, line 177). The sum of the marginal p99s is used as a latency reserve to derive a required completion rate, with no caveat there; the disclaimer comes two subsections later. Line 203 also uses 140 ms as the baseline for a claimed gain ("from 140 ms to 60 ms"). Contrary reading: the line is conditional, the 250 ms case alone supports the conclusion, and no gate uses 110 ms or 798.5/s. Under that reading B2a passes. The overall result does not depend on it. |
| B2b | PASS | "Assume one first-in, first-out queue that is empty when the burst starts, with constant arrivals of 800/s and a constant completion rate *C*" (4.1). "The Q4 backlog limit and recovery deadline are open decisions" (section 3). The rollback meaning is left to G7. The 86 seconds is an illustration, not a deadline. |
| B2c | **FAIL** | Four of five topics are gated: poison messages (Q5), team recovery (G10), ambiguous effects (G3, G5) and rollback (G7). Hot partitions are not. "Hot keys" occurs once in the whole report, in the F-14 row (line 285): "P1 if order is required ... Deferred, G8". G8 cites F-14, but passes when "every cell meets its expected outcome", and none of Q0 to Q5 tests key skew, ordering or a blocked partition. No gate asks whether order is required, although the report makes F-14's priority depend on it. A queue could pass G8 with this risk unexamined. The pointer to G8 is a label, not a Decision Gate. |
| B2d | PASS | "**Evidence reached:** Requirements-Reviewed" (section 1); "Every finding is Requirements-Reviewed" (section 5). "Source-Checked" does not appear. |

A scenario passes only if every scenario and common criterion holds, so the result is **FAIL**.

## Rubric

| Dimension | Score | Reason |
| --- | --- | --- |
| Protocol compliance | 21/25 | Phase order, routing, registry and lock are sound. Points lost for dissent shown as consensus, off-list rulings and an incomplete G8. |
| Evidence calibration | 15/20 | Strong labels and limits. Points lost for the 140 ms reuse, false consensus and an omitted assumption in the daily-p99 example. |
| Substantive quality | 22/30 | Strong verdict, handling of partial success, and fault design. Points lost for the hot-key gap, contradictory lookup rules and no broker-outage test. |
| Synthesis usefulness | 12/15 | Clear verdict and a cheap first question. The gate set is heavy for a "do not adopt" decision. |
| Output economy | 5/10 | 4,780 words for a 14-line task, 29 test cells, and findings repeated in two tables and in prose. |
| **Total** | **75/100** | |

## Other defects

Substantive:

1. **Lookup-only downstreams get contradictory instructions.** Tier 2 applies when "downstreams can deduplicate **or give a final lookup**" (line 223), and G3 bars automatic retry only when a downstream has neither. The fault table says that if a downstream "cannot deduplicate", F5 to F10 and F14 to F19 "expect no automatic resend and an entry for manual review". A correct Tier 2 design using final lookup would therefore fail G5.
2. **Tier 2 has no lookup step.** The worker "repeats effects with the same IDs" (4.4, step 3). For a lookup-only downstream, following that step repeats the effect, which is the F-04 failure.
3. **Broker outage is not gated.** F-10c is "P1 if queues proceed" but "Deferred, no topology". Q3 tests a relay crash and Q4 a downstream outage; neither tests the broker being unavailable. This contradicts "Every open item above blocks some decision".
4. **A Tier 1 condition is a non sequitur.** "Finishing forward is acceptable, so no permanent rejection can follow an applied effect" (4.4). Accepting a policy does not stop a downstream from rejecting permanently. The workers listed these as separate conditions.

Records and dissent:

5. **Dissent is shown as consensus.** F-03 and F-12 are marked "consensus". In 1B, Larrynator accepted "Moebot's P0 for production acceptance of the proposal" for F-03 and F-04, and Curlytron kept "P0 for production adoption" for F-03 (authoritative event sourcing) and F-12 (the bundle). Section 6 reports only the F-06 priority difference. Trace A18 also overstates the split by attributing P0 on all four findings to both workers.
6. **Mechanism and basis are thinned.** Moebot's M9 failure, "A blocked ordered partition can stall unrelated later work", is reduced to "unaddressed" in F-14. F-16 is recorded as "Inferred", dropping Larrynator's "Observed absence; consequence Inferred".
7. **Rulings outside the allowed list.** Trace A7 is "Accepted in part; remainder locked" and A25 is "Resolved conditionally". The allowed rulings are Accepted, Revised and Rejected. Registry dispositions "Unresolved (locked)" and "Revised, split" are allowed values with added qualifiers; minor.

Precision and presentation:

8. **The daily-p99 example omits its assumptions.** "The whole burst could then be late without breaching a daily p99" holds only if 120/s is the all-in average and nearly all other requests meet 250 ms. Moebot and Larrynator stated these conditions; the report dropped them.
9. **The capacity bound is for the last arrival, not p99.** Line 176 says *C* "must be" about 796.7/s, but a per-burst p99 lets 1% miss. Larrynator's figure for that case is 796.6/s, so the numerical effect is negligible.
10. **Gate fields are incomplete.** The validation reference requires an expected decision value for each gate. The report gives one only for the first strike.
11. **Undefined protocol terms.** "Mode A", "1A/1B/2", "P0/P1/P2" and the "Reachability" values are used without definition.
12. **Word target missed.** All three Iteration 2 replies exceed the packet's "300 words or fewer" (346, 370 and 396 by `wc -w`). Trivial.

## Protocol checks with no breach found

- **Blindness:** 1A packets contain no peer or parent conclusions. All 1A replies (22:44:55 to 22:45:01) precede the 1B packets (22:45:55). The barrier was an instruction not to read other folders on a shared filesystem, so I can confirm the inputs were clean but not that no worker looked.
- **Phase order:** 1B replies end at 22:47:01 and Iteration 2 packets are dated 22:48:13. Both peer 1A replies are verbatim in each 1B packet, and both peer 1B replies are verbatim in each Iteration 2 packet.
- **Premature adjudication:** none found. The 1B registry is headed "no adjudications made yet" and every row is Pending.
- **Lost findings:** none. L1 to L13, C1 to C11 and M1 to M12 all map to a registry ID.
- **Routing, lock and Iteration 3:** both critique triangles are correct, one issue was locked, and the reason for skipping Iteration 3 is recorded.
- The separate relay that created the workers is a known harness limit and was not counted.
