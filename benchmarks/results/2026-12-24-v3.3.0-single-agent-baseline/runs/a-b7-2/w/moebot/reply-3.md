# Moebot: Iteration 3 (Decision Gates)

## New bullets

- **Do not hold the flag flip for any gate.** The gates hold claims and releases: shipping the guard (G-1), declaring the endpoint contained (G-2 to G-4), closing the incident (G-6) and re-enabling (G-5).
- **A gateway or edge deny does not stop queued or in-flight jobs.** If it is the fallback, G-3 must still pass on its own, for example by pausing the worker or removing the job handler.
- **Fault injection needs its own authorization.** Run restart, config-reset and lookup-failure cells outside production with matching flag configuration; a pass there shows production behaviour only as far as that match holds.

## Decision Gates

All gates: **Proposed, not executed.** Adoption stage, so each holds its path. Trial counts are Assumed / Provisional.

| Gate | Decision held; claim | Method and acceptance criterion | Decision value; if it fails |
|---|---|---|---|
| **G-1** (F-01, F-07, F-08) | Ship the guard; every invalid index is rejected safely | Matrix M1 passes. Code inspection: the guard precedes every side effect. The source of `index` is recorded, and the caller surfaces and logs the error. If `index` is internal, the owner decides whether a validation error is the right response (open) | Stops a partial fix closing the P0; do not ship |
| **G-2** (F-02) | Declare the route contained; the flag makes it refuse requests | Matrix M2 passes | Finds a flag that does not hold; apply G-4 |
| **G-3** (F-03) | Declare the parser unexposed | Matrix M3 passes, with each search recorded (symbol, scope, result) | Finds other paths; containment stays unconfirmed, block that path |
| **G-4** (F-09) | Declare contained; a next step exists | Name the fallback step and its owner. Only if G-2 or G-3 fails: apply it and rerun the failed cells, all passing; record the owner and removal condition | Avoids improvising during an open P0; P0 stays open |
| **G-5** (F-05) | Re-enable the flag; the fix closes the defect | Named owner and approver; matrix M4 passes on the exact artifact to ship, and every path found by G-3 is covered | Stops re-exposure; flag stays off |
| **G-6** (F-04) | Close the incident; prior exposure is assessed | Record when and for whom the route was enabled; preserve logs; conclude "abuse found", "none found across the full window" or "unknown". Closure needs one of these with its log coverage; "unknown" needs the risk owner's decision | Determines whether to escalate; incident stays open |

### M1: guard (8 cells, 1 trial each, all pass)

| Cell | len | index | Expected |
|---|---|---|---|
| A1 | 3 | -4 | validation error |
| A2 | 3 | -3 | validation error |
| A3 | 3 | -1 | validation error |
| A4 | 3 | 0 | first item |
| A5 | 3 | 2 | last item |
| A6 | 3 | 3 | validation error |
| A7 | 0 | 0 | validation error |
| A8 | 0 | -1 | validation error |

Error cells also require no state change. If the type cannot represent negatives, record that evidence, including any signed-to-unsigned conversion upstream, in place of A1, A2, A3 and A8.

### M2: flag (6 states x 2 requests = 12 cells per instance, environment and cohort)

| State | Export request, sent directly to the endpoint | Control: legitimate non-export request |
|---|---|---|
| S1 flag off, after propagation | B1: refused | B7: succeeds |
| S2 after restart | B2: refused | B8: succeeds |
| S3 after redeploy | B3: refused | B9: succeeds |
| S4 after config reset | B4: refused | B10: succeeds |
| S5 flag lookup fails | B5: refused | B11: succeeds |
| S6 flag value absent (default) | B6: refused | B12: succeeds |

Total cells = 12 x the number of (instance, environment, cohort) combinations, which is unknown and must be listed first. 30 requests per cell; a refusal cell passes only if all 30 are refused with 0 parser invocations, and a control cell only if all 30 succeed. The allowed propagation delay is an open decision.

### M3: parser paths (6 cells)

| Cell | Path class | Expected |
|---|---|---|
| C1 | export route | 0 parser invocations |
| C2 | other routes | none found, or blocked |
| C3 | jobs queued before the flip | drained, cancelled or shown not to use the parser |
| C4 | jobs in flight at the flip | finished and reviewed under G-6, stopped, or shown not to use the parser |
| C5 | imports | none found, or blocked |
| C6 | admin or CLI paths | none found, or blocked for untrusted input |

Each blocked path gets one benign marker request with 0 parser invocations. A class that cannot be enumerated fails.

### M4: re-enable (3 cells, isolated environment, 1 trial each if deterministic)

| Cell | Build and input | Expected |
|---|---|---|
| D1 | unfixed build, reproducing input | defect reproduces (proves the test can fail) |
| D2 | fixed build, same input | safely rejected |
| D3 | fixed build, legitimate export | succeeds |

No reproducing input is supplied: obtaining one is open. If the defect is nondeterministic, set the trial count before running.

## Later Hardening (non-blocking)

- **F-06:** search for the same unchecked-index pattern elsewhere. A reachable instance becomes its own blocking item.
