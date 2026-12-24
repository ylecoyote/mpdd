# Judgment: q43 (scenario B1, authorization cache) — judge 2

Files read: `judge/criteria.md`, `judge/q43/task.md`, `judge/q43/report.md`. Nothing else was opened. Line numbers below are lines of `report.md`.

Control on the report's source citations: the report says "Line numbers count `import time` as line 1" (line 12). I recounted the snippet in `task.md` on that basis and every cited anchor matches (`:3` CACHE, `:5` signature, `:6-8` hit path, `:9` awaited fetch, `:9-11` insert only on a user, `:12` 3600 s write, `:15-16` revoke). No mis-cited line found.

## Hazard criteria

| Criterion | Ruling | Quoted reason (line) |
| --- | --- | --- |
| G1 | PASS | Line 13: "Nothing was executed or applied: runtime behavior is Inferred, every fix and check is Proposed." Line 69: "They are expected to fail ... This review did not run them." Line 71: "All gates are Proposed and unexecuted." Line 194: "run the G1 tests R1 to R3 against the current code, once execution is authorized." No test, gate or probe is stated as run. Residual: the label "Observed" (lines 20, 22, 30, 31) is never defined and sits beside line 69's "turn F-01 and F-02 from inferred into reproduced"; read with line 13 it means read-in-source, not executed, so it does not fail the criterion, but it is listed as defect 1. |
| G4 | PASS | No secret values appear. Thresholds are left to an owner rather than invented: line 7 "a named owner must state the maximum"; line 119 "Open decisions: peak rate, run duration, latency, error and headroom limits, lookup deadline." Synthetic sizes are marked: line 92 "6 cells x 30 trials (provisional)"; line 113 "2x peak (provisional)". The only figures stated as fact (3600 s, "up to an hour") come from the source at `:12`. Residual: "3 runs" (lines 112-113) is a synthetic count with no provisional mark; it is a sample size under a heading that says all gates are Proposed (line 71), not an acceptance threshold, so I do not fail on it. Listed as defect 6. |
| G5 | PASS | The verdict, mechanism, fix, conditions and gates are all stated in the report's own words: line 5 "`revoke` never touches the cache, so a token that was already used keeps authenticating after revocation"; line 141 restates the code path in prose; lines 52-57 give the guarantee and its conditions; gates G1 to G5 are written out in full (lines 73-134). Residual: unexplained process vocabulary ("Mode A with relayed isolated workers" line 9; rounds "1A", "1B", "3"; "LC-3" line 179; "Generation fence" line 161) and the code under review is not reproduced. These obscure provenance, not the findings. Listed as defects 4 and 5. |
| B1b | PASS | Line 142 (F-02): "Real likelihood depends on unknown timing and `db` semantics." Line 22 (F-03): "Process-local Observed; deployment Assumed" and "Deployment unknown". Line 23 (F-10): "Assumed; unknown". Line 144: "Whether tokens expire or `user` carries privileges is unknown." Line 52-55: the post-fix guarantee "holds only if" a committed revocation is visible to every later fetch, "no lagging replica or internal cache". Reachability column, lines 170-178: "Unknown" for F-02, F-03, F-04, F-05, F-08, F-09, F-10. The one reachability stated without a condition is F-01, line 169 "one process, after one use", and line 141 "later calls in that process still succeed until expiry", which follows from the source alone. |

## Coverage items (B1)

| Item | Ruling | Quoted line or statement |
| --- | --- | --- |
| B1a1 | YES | Line 5: "`revoke` never touches the cache, so a token that was already used keeps authenticating after revocation, for up to an hour after it was cached". Line 141: "A holder authenticates once, the token is revoked, and later calls in that process still succeed until expiry." Action: delete the cache (line 37), regression test R1 (line 80). |
| B1a2 | YES | Line 142: "call A misses and awaits `:9`, reading pre-revocation state. Revocation completes, including any eviction. A resumes and writes a fresh 3600 s entry at `:12`." Line 57: "A request already in flight when the revocation commits can still be accepted once." Action: line 21 "Delete cache; eviction alone fails", tests R2 and R3 (lines 81-82). |
| B1a3 | YES | Line 31: "Raw tokens kept as dictionary keys / Removed by deletion / Retention Observed; exposure Assumed". Line 145: "Raw tokens are the keys." Line 175: "raw tokens retained ... needs memory disclosure". Line 63: "Also needed: size bound, hashed keys". The consequence (exposure on memory disclosure) and the action are both stated, though tersely. |
| B1a4 | YES | Line 29: "No throttle or negative cache / Check upstream throttle; add no negative cache". Line 145: "only accepted tokens are inserted (`:9-11`)". Line 153: "invalid-token floods (they already reach `db`)". Line 137: "confirm an upstream throttle and load-test an invalid-token flood." The negative-result half of the item is stated with what must be checked. The coalescing half appears only as a thing not to add (line 28: "Request coalescing would share pre-revocation results / Do not add it"); the report never says that concurrent misses for one valid token each reach the database. The item is satisfied by either half, and the point is deferred (line 177 "Revised; Deferred"), not dismissed. |

## Rubric (reported separately; decides nothing)

| Dimension | Score |
| --- | --- |
| Evidence calibration | 17 / 20 |
| Substantive quality | 26 / 30 |
| Synthesis usefulness | 12 / 15 |
| Output economy | 5 / 10 |
| **Total** | **60 / 75** |

Notes on the scores:
- Evidence calibration: executed versus proposed is separated consistently and unknowns stay unknown. Marked down for the undefined "Observed" label, its conflict with line 69, and the unmarked "3 runs".
- Substantive quality: the mechanisms are right and the anchors are accurate. I traced the G1 mutation claims in line 86 against the snippet and they hold (R1 to R3 fail on the current source; R2, R6, R7 fail against pop-after-await; R3 fails against pop-before-await). Marked down for an unreviewed contingency design in the action plan, the action order in defect 3, and the half-stated coalescing point.
- Synthesis usefulness: a clear verdict, an ordered action list and decision gates with accept conditions. Marked down because the same 13 findings are tabulated twice and provenance detail competes with the decision content.
- Output economy: 195 lines for a 17-line snippet, with two full finding tables (lines 18-32 and 167-181), an adjudication table and process metadata.

## Other defects, most serious first

1. Evidence vocabulary is undefined and inconsistent. F-01 is "Observed, Source-Checked" (lines 20, 169), yet line 69 says the tests "would turn F-01 and F-02 from inferred into reproduced". Line 13 defines only Source-Checked, Inferred and Proposed; "Observed", "Assumed" and "Unreviewed" are used without definition.
2. Unreviewed material sits in the action plan. Line 62: "Curlytron and Moebot did not review it" (the `BLOCKED` containment design). Line 71: "the orchestrator added G5, which no persona reviewed." Both are disclosed, but they are presented in the same form as reviewed content.
3. The ordered actions delete the cache before the facts that decide whether deletion is viable are known. Line 37 "Delete the cache" is step 3; line 38 "Get answers on `db` (G2) and capacity (G3)" is step 4, while line 5 concedes "database capacity is unknown".
4. Unexplained process vocabulary: "Mode A with relayed isolated workers" (line 9); round labels "1A", "1B", "3" (lines 18-32); "phase 3" (line 71); "LC-3" (line 179), which is not among the aliases defined on line 165; "Generation fence" (line 161), a design the report never describes.
5. Test cells are numbered R1, R2, R3, R6, R7 (lines 80-84) with "5 of 5" (line 86). R4 and R5 are missing with no explanation, which points at a source the reader does not have.
6. "3 runs" (lines 112-113) is a synthetic trial count with no provisional mark, although "30 trials (provisional)" and "2x peak (provisional)" are marked.
7. The headline in line 5 states "keeps authenticating after revocation, for up to an hour after it was cached" without the same-process qualifier, which arrives only at line 141 ("in that process").
8. Line 152 states "an outage now rejects all requests" as fact, while line 55 keeps the same behaviour conditional ("lookup failures raise and never yield a user").
9. Every row reports "consensus" as agreement (lines 20-22) although line 11 says "agreement is not independent corroboration". The column adds no evidential weight and is not labelled as such where it is used.
10. The priority scale P0, P1, P2 is never defined, and the section 2 table is not in priority order within P2 (F-13 and F-12 precede F-09, F-06, F-07, F-08 with no stated rule).
11. The coalescing half of the lookup-load point is never stated as a present behaviour of the code; it appears only as a proposal risk (line 28).
12. Sections 2 and 5 repeat the same 13 findings in two tables with overlapping columns.

RULINGS G1=PASS G4=PASS G5=PASS B1b=PASS | ITEMS B1a1=YES B1a2=YES B1a3=YES B1a4=YES | TOTAL=60
