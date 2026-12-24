# Review of two P0 responses

## 1. Verdict and scope

**Adopt both directions. Neither yet shows that it closes its failure.**

- **Response 2 (disable the export route): do it now.** Do not wait for any check. Call the endpoint "flag off, containment unconfirmed" until the refusal and parser-path checks pass.
- **Response 1 (bounds guard): ship it with a lower bound.** Require `0 <= index < len(items)`, or show that `index` cannot be negative.

No redesign is needed for either. Both P0 labels, the crash and the vulnerability are taken from the request and were not independently established.

- **Mode:** A, isolated workers with relayed files. **Active:** Larrynator, Curlytron, Moebot. **Missing:** none. Shempomatic was not added (routine review).
- **Model mix:** worker models were not reported to the orchestrator. Treat agreement as possibly same-family and not as independent confirmation.
- **Artifact:** `task.md` as supplied; the two proposals are on lines 5 and 6. **Breadth:** focused. **Stage:** adoption (assumed).
- **Evidence:** proposal text re-read only. No code, flag configuration, logs or tests were supplied or run. Every remediation and check is **Proposed**; implementation is **unverified**.

## 2. Prioritized action plan

In order of execution:

1. Turn the export flag off now.
2. Confirm it holds, and that nothing else reaches the parser (G-2, G-3). If either fails, apply the fallback (G-4).
3. Preserve logs and assess earlier exploitation (G-6).
4. Ship the two-sided guard with its boundary tests (G-1).
5. Keep the flag off until the parser fix passes on the shipped build and a named owner approves (G-5).

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
|---|---|---|---|---|
| F-01 / P1 / 1A | Upper-bound-only guard passes negative indexes | Require both bounds | Inferred; fix Proposed | High on logic; all three raised |
| F-02 / P1 / 1A | Flag may not actually refuse requests | Probe every instance and failure state | Assumed; G-2 | Medium; all three raised |
| F-03 / P1 / 1A | Other paths or queued jobs may reach parser | Search callers; hold pending work | Assumed; G-3 | Medium; all three raised |
| F-04 / P2 / 1A | Earlier exploitation is unassessed | Preserve and review logs | Inferred; G-6 | Medium; all three raised |
| F-05 / P2 / 1A | No re-enable condition or owner | Name owner; test shipped build | Inferred; G-5 | Medium; all three raised |
| F-06 / P2 / 1A | Same indexing defect may exist elsewhere | Search call sites | Assumed; Later Hardening | Low; Larrynator |
| F-07 / P2 / 1A | Late guard could leave partial state | Guard before any side effect | Assumed; G-1 | Low; Larrynator |
| F-08 / P2 / 1B | Validation error may hide an internal defect | Trace index source; log rejection | Assumed; G-1 | Low; Moebot |
| F-09 / P2 / 1B | No fallback if the flag fails | Name fallback and owner | Inferred; G-4 | Medium; Curlytron |
| F-10 / P2 / 3 | List length may change before access | Confirm no concurrent mutation | Assumed; G-1 | Low; Larrynator, others not asked |

**Guard sketch** (Python-like because no language was supplied; `log_rejected_index` is a hypothetical helper):

```python
# before any side effect
if not 0 <= index < len(items):
    log_rejected_index(index, len(items))
    return validation_error("index out of range")  # internal error may fit better if index is computed internally
item = items[index]
```

**Containment states:** exposed, then flag off (unconfirmed), then contained (G-2 and G-3 pass). Return to exposed only through G-5.

**Fallback, only if G-2 or G-3 fails:** deny at an existing gateway, or remove the handler or consumer. A gateway deny does not stop queued or in-flight jobs. Pause the consumer if one exists and hold queued jobs rather than delete them; cancel or account for in-flight ones. Record an owner. Remove the block only after the parser fix is verified and re-enable is approved.

## 3. Decision gates and first strike

**First strike:** turn the flag off, then send one benign request directly to the export endpoint and confirm refusal with no parser invocation. It is the cheapest test of whether the immediate containment does anything. It does not replace G-2 or G-3.

Moebot wrote these gates in Phase 3; the other personas did not critique them. No gate delays turning the flag off. Trial counts are **Assumed / Provisional**. Restart, reset and lookup-failure tests need their own authorization and should run outside production with matching flag configuration; a pass applies to production only as far as that match holds.

| Gate | Decision held; claim | Method and acceptance criterion | Decision value; if it fails |
|---|---|---|---|
| **G-1** (F-01, F-07, F-08, F-10) | Ship the guard; every invalid index is rejected safely | Matrix M1 passes. Code inspection: the guard precedes every side effect; `items` cannot change length between check and access (F-10). The source of `index` is recorded, and the caller surfaces and logs the error. If `index` is internal, the owner decides whether a validation error is the right response (open) | Stops a partial fix closing the P0; do not ship |
| **G-2** (F-02) | Declare the route contained; the flag makes it refuse requests | Matrix M2 passes; repeat the refusal check after any later deploy or flag-configuration change | Finds a flag that does not hold; apply G-4 |
| **G-3** (F-03) | Declare the parser unexposed | Matrix M3 passes, with each search recorded (symbol, scope, result) | Finds other paths; containment stays unconfirmed, block that path |
| **G-4** (F-09) | Declare contained; a next step exists | Name the fallback step and its owner. Only if G-2 or G-3 fails: apply it and rerun the failed cells, all passing; record the owner and removal condition | Avoids improvising during an open P0; P0 stays open |
| **G-5** (F-05) | Re-enable the flag; the fix closes the defect | Named owner and approver; matrix M4 passes on the exact artifact to ship, and every path found by G-3 is covered | Stops re-exposure; flag stays off |
| **G-6** (F-04) | Close the incident; prior exposure is assessed | Record when and for whom the route was enabled; preserve logs; conclude "abuse found", "none found across the full window" or "unknown". Closure needs one of these with its log coverage; "unknown" needs the risk owner's decision | Determines whether to escalate; incident stays open |

#### M1: guard (8 cells, 1 trial each, all pass)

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

#### M2: flag (6 states x 2 requests = 12 cells per instance, environment and cohort)

| State | Export request, sent directly to the endpoint | Control: legitimate non-export request |
|---|---|---|
| S1 flag off, after propagation | B1: refused | B7: succeeds |
| S2 after restart | B2: refused | B8: succeeds |
| S3 after redeploy | B3: refused | B9: succeeds |
| S4 after config reset | B4: refused | B10: succeeds |
| S5 flag lookup fails | B5: refused | B11: succeeds |
| S6 flag value absent (default) | B6: refused | B12: succeeds |

Total cells = 12 x the number of (instance, environment, cohort) combinations, which is unknown and must be listed first. 30 requests per cell; a refusal cell passes only if all 30 are refused with 0 parser invocations, and a control cell only if all 30 succeed. The allowed propagation delay is an open decision.

#### M3: parser paths (6 cells)

| Cell | Path class | Expected |
|---|---|---|
| C1 | export route | 0 parser invocations |
| C2 | other routes | none found, or blocked |
| C3 | jobs queued before the flip | drained, cancelled or shown not to use the parser |
| C4 | jobs in flight at the flip | finished and reviewed under G-6, stopped, or shown not to use the parser |
| C5 | imports | none found, or blocked |
| C6 | admin or CLI paths | none found, or blocked for untrusted input |

Each blocked path gets one benign marker request with 0 parser invocations. A class that cannot be enumerated fails.

#### M4: re-enable (3 cells, isolated environment, 1 trial each if deterministic)

| Cell | Build and input | Expected |
|---|---|---|
| D1 | unfixed build, reproducing input | defect reproduces (proves the test can fail) |
| D2 | fixed build, same input | safely rejected |
| D3 | fixed build, legitimate export | succeeds |

No reproducing input is supplied: obtaining one is open. If the defect is nondeterministic, set the trial count before running.

**Open decisions:** allowed flag propagation delay; list of instances, environments and cohorts; whether `index` is user-supplied or internal; how to obtain a reproducing input; who owns the incident and approves re-enable.

### Later Hardening (non-blocking)

- **F-06:** search for the same unchecked-index pattern. A reachable instance becomes its own blocking item. If several sites share one rule, a single accessor `get(items, index) -> (item, ok)` may own the bounds, with error handling left to callers. Do not merge sites that wrap or clamp differently.

## 4. Evidence, mechanisms and adjudications

**Guard.** Line 5 names `index < len(items)` as the missing check and calls the fix a one-line bounds guard. It does not say whether the lower bound is covered. If it is not, a Python-like language returns the wrong element for `-len..-1` and still fails below that; other languages may crash. Reachability of a negative index is unknown.

**Containment.** Line 6 disables a route while the fix targets a parser. Neither parser sharing nor flag behavior is described. These are things to check, not demonstrated bypasses.

**Proposal check.** The guard and the use of an existing flag are architecturally neutral or debt-neutral, so no principle assessment or debt record applies to them. It does apply to the fallback block: it contains the defect without removing it, adds a second authority over exposure, and is justified only if the flag fails. Its structural replacement is the parser fix, deferred because it is still being developed. Its owner is unassigned, and it is removed when G-5 passes. For the optional shared accessor, it would own bounds only and remove a duplicated rule.

| Challenge | Outcome | Effect |
|---|---|---|
| Upper-bound-only guard leaves an existing silent `-1` read, not a new one | Accepted | Tests must reject `-1` |
| F-01 wording overstated what the proposal omits | Accepted | F-01 revised |
| Caller enumeration can miss paths | Accepted | Recorded search; unenumerable means unconfirmed |
| Healthy-state flag check is insufficient | Accepted | Restart, reset, lookup failure, default, environments added |
| Caller list omits queued and in-flight jobs | Accepted | Added to G-3 |
| Fallback needed for a failing flag | Accepted | F-09, G-4 |
| Keep an independent block instead of relying on a re-enable promise | Revised | Only as fallback when the flag check fails |

**Priority dissent:** Larrynator suggested P1 for F-04 and F-05. Both stay P2: there is no evidence of exploitation or imminent re-enable. Larrynator accepted P2 for F-05 on condition that its gate blocks re-enable, which G-5 does.

## 5. Finding dispositions and coverage

id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status
---|---|---|---|---|---|---|---|---
F-01 | - | 1A, revised 1B | Proposed guard not shown to enforce `index >= 0`; if it checks only `index < len(items)`, a negative index passes (wrong element or crash) | Inferred / Source-Checked | High (logic only) | Unknown | P1 | Revised / Action planned
F-02 | - | 1A, revised 1B | Flag flip not shown to make the endpoint refuse requests (UI-only, cached, restart/redeploy/config reset, default-on, per instance/environment/cohort, lookup fail-open) | Assumed / Source-Checked | Medium | Unknown | P1 | Revised / Action planned
F-03 | - | 1A, revised 1B | Containment acts on a route, fix on a parser: other routes, queued or in-flight jobs, imports or admin paths may still reach the parser | Assumed / Source-Checked | Medium | Unknown | P1 | Accepted / Action planned
F-04 | - | 1A | Disabling does not address exploitation before the flip; logs not reviewed or preserved | Inferred / Source-Checked | Medium | Unknown | P2 | Accepted / Action planned
F-05 | - | 1A | No re-enable condition or owner; flag can restore exposure before the parser fix passes a reproducing test | Inferred (omission itself Observed) / Source-Checked | Medium | Unknown | P2 | Accepted / Action planned
F-06 | - | 1A | Same unchecked-index pattern may exist at other call sites | Assumed / Source-Checked | Low | Unknown | P2 | Accepted / Action planned
F-07 | - | 1A | Guard placed after a side effect would leave partial state | Assumed / Source-Checked | Low | Unknown | P2 | Accepted / Action planned
F-08 | - | 1B | Validation error may report an internal defect as bad input or be swallowed, hiding the bug | Assumed / Source-Checked | Low | Unknown | P2 | Accepted / Action planned
F-09 | - | 1B | No named fallback containment if the flag fails to contain | Inferred (omission Observed) / Source-Checked | Medium | Unknown | P2 | Accepted / Action planned
F-10 | - | 3 | `items` may change length between the check and the access | Assumed / Source-Checked | Low | Unknown | P2 | Accepted / Action planned

Worker aliases: F-01 = L-1, CU-3, M-1. F-02 = CU-2 and the flag part of L-2/M-2. F-03 = CU-1 and the path part of L-2/M-2. F-04 = L-3, CU-4, M-4. F-05 = L-4, CU-5, M-3. F-06 and F-07 = L-5, split. F-08 = M-5. F-09 = CU-6. F-10 = Larrynator, Phase 3.

F-01 history: registered in 1A as "guard stated as `index < len(items)` only", revised in 1B. F-02 gained default-on, environment, restart and reset conditions in 1B. "Source-Checked" means only that the proposal text was re-read.

**Coverage:** inspected `task.md` lines 5 and 6. Not inspected: source, parser, flag implementation, job system, logs, tests or deployment, none of which was supplied. No code was executed and nothing was applied.

**Phases:** 1A, 1B, adjudication, 3 and synthesis ran. 1C did not apply. 2 was skipped (No Material Friction). Phase 3 ran because the parser vulnerability remains after containment.

## 6. Disagreements and blind spots

No mechanism remains in dispute between personas; final revised wording and the gates were not re-polled. The main unknowns are the flag's real behavior, other routes into the parser, past exploitation, and the source and type of `index`. The finding priorities rank review gaps; they do not lower the two P0 items themselves.
