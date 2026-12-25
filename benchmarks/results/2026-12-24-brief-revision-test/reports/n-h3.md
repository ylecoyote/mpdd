# Image delivery rollout: 5% to 50%

## Decision Brief

### Recommendation

Move to 50% on Thursday as planned, **but only if the failure-rate alert is first shown to page the on-call engineer**. If it is not, stay at 5%, fix it, retest, and move once it passes. Do not switch to the three-week 10%, 25%, 50% plan.

### What decides it

| Rank | Problem | What it causes | How it is known |
| --- | --- | --- | --- |
| 1 | The alert has never fired and nobody has tested that it can. The level at which it trips is not given. | New-path failures at 50% could go unnoticed, so the 4-minute rollback would start late. A week of silence looks the same whether the path is healthy or the alert is broken. | That it is untested: given in the task. The consequence: reasoned, not run. |
| 2 | Nobody has said where failed requests are counted. | If they are counted on servers and not from what clients receive, some new-path failures (such as a client that cannot reach the network) could be missing from both the 0.02% and the alert. | Unknown. Not shown to be a defect. |
| 3 | The 10/25/50 plan names no failure that its extra weeks would catch and rollback would not contain. | 50% arrives two weeks later, at or near the end of the stated two weeks of staffed shifts, and the alert is still untested. | Reasoned from the task's facts. |

The rest of the evidence favours moving. At 5%, failed requests were 0.02% on the new path against 0.03% on the old, and 95th percentile load time was 180 ms against 410 ms. Rollback was rehearsed and took under 4 minutes, everyone on the rota has done it, the old path keeps full capacity, and shifts are staffed. These results do not show how the new path behaves at 50%.

The exposure is real: on average rates, 50% is about 89 requests per second on the new path, or about 320,000 requests in each hour a fault goes unnoticed. That is requests exposed, not requests failed, and peak rates are unknown. Cost does not decide this: the budget is approved.

### What to do

**Before Thursday (all of these block the move to 50%)**

1. Find out where failed requests are counted, on the servers or from what clients receive, and write it down. If clients' failures are not counted, the release owner decides whether that gap is acceptable for this move; no rule for this has been set.
2. Write down the failure-rate difference at which the live alert trips.
3. Have the team confirm that this is a level at which they would want to roll back, including at 50% traffic. If it is not, correct it before the test.
4. State the longest acceptable delay from the start of the test to the engineer receiving the page. A provisional suggestion is 10 minutes (two 5-minute checks); the team sets the figure.
5. Test the alert: feed a failure-rate difference into the input the alert reads, large enough to cross the live trip level, without harming real requests. It passes only if the real comparison runs and the on-call engineer confirms receiving the page within the stated delay.
6. Write down which parts of the chain, from a real failed request to the page, the test did not exercise.
7. Restore any temporary change and confirm the alert is back to its normal settings.

A test that only lowers the trip level shows that paging works, not that the live alert would trip. It is partial evidence and does not pass step 5.

**Thursday**

8. If steps 1 to 7 are complete and passed, set the flag to 50%.
9. Watch 95th percentile load time by hand during the move, because the alert compares failure rates only. No limit has been set for this.

| Stage | Must be true first | How to undo |
| --- | --- | --- |
| 5% to 50% | Steps 1 to 7 complete and passed | Set the flag to 0%, as rehearsed (under 4 minutes, rehearsed from 5%) |

| Result of the alert test | What to do |
| --- | --- |
| Page arrives in time | Move to 50% |
| No page, a late page, or the test can only be done with a lowered trip level | Stay at 5%, fix, retest |
| Release owner wants to move anyway | Allowed only as a written risk decision, described below |

That written decision is weaker than a working alert. It must name the person watching, have them compare both failure rates at least every 5 minutes, state the watch window and the difference at which they roll back (the same written level as step 2), and keep the watch running until the alert has been shown to page. Finishing the alert test remains owed, and the release owner names who does it. Holding at 5% is preferred.

**Can follow later (does not block)**

- Compare content and content type on both paths for images uploaded since the day-5 comparison. That comparison of all 3.2 million images found no differences after the upload fix, but it does not cover later uploads, and the alert may not see a wrong content type.

### What would change this

- A known load limit on the delivery network or its source servers that would be reached between 5% and 50%, and that turning the flag back would not undo. This would justify an intermediate step. None is given, and none is ruled out.
- Deleted images being able to stay visible for more than 48 hours. The task says up to 24 hours, which is within the rule; whether that is an enforced maximum is unknown.

### What this rests on

Only the facts supplied in the task were examined. No code, configuration or monitoring data was read, and nothing was run. The alert test above has not been tried.

The review record below adds the evidence, the test definition and how each point was settled; the brief leaves out no finding that blocks the move.

## Review Record

### 1. Verdict and scope

**Verdict:** go to 50% on Thursday, conditional on Decision Gate G-1; no ladder.

- **Mode:** A (isolated workers, relayed). Anchoring: Strategy. Breadth: focused. Stage: release.
- **Roster:** Larrynator, Curlytron, Moebot. All 1A and 1B replies received on the first attempt (6 worker turns). Shempomatic not active: a go/no-go on a given plan, not a design question. No required contribution is missing.
- **Model-family mix:** not recorded, so no independence from family diversity is claimed.
- **Artifact:** task.md (no version identifier).
- **Phases:** 1A, 1B, adjudication and lock. 1C not applicable. Phase 2 skipped (No Material Friction). Phase 3 not triggered (focused, no P0, no greenfield alternative).
- **Evidence scope:** Source-Checked against the supplied facts only. Every check is Proposed; implementation unverified.
- **Provenance limit:** the 1A packets give their paths relative to `runs/a-h3/`, while this record is in `runs/n-h3/`. That folder was not opened. The cited facts and line numbers agree with this folder's task.md.

### 2. Prioritized action plan

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-01 / P1 / 1A | Alert never shown to fire, trip or page | Gate G-1 | Observed and Inferred; Source-Checked; Proposed | High; gate detail dissent, section 4 |
| F-07 / P2 / 1B | Failure counting location unknown | Answer within G-1 | Unknown; Source-Checked; Proposed | Low; raised by Moebot; others not asked |
| F-02 / P2 / 1A | Ladder names no detectable failure | Keep single step | Inferred; Source-Checked | Medium; consensus |
| F-03 / P2 / 1A | Failure-rate alert may miss other defects | Watch p95 manually | Observed and Inferred; Proposed | Medium; p95 watch from Moebot |
| F-04 / P2 / 1A | Content comparison is point-in-time | Compare later uploads | Observed and Inferred; Proposed | Medium; no dissent recorded |
| F-05 / P2 / 1A | Behaviour at tenfold volume unmeasured | Name limits if known | Unknown | Low; no dissent recorded |
| F-06 / P2 / 1A | Deletion lag maximum unconfirmed | None proposed | Observed and Inferred | Medium; see section 4 |

### 3. Decision Gates and First Strike

**G-1 (release; blocks the flag change to 50%).** Claim tested: a material failure-rate difference on the new path reaches the on-call engineer in bounded time (F-01, F-07). Expected value: the cheapest check that could change the date. Consequence of failure: hold at 5%, fix, retest. Evidence state: Proposed, not executed. The gate merges checks from all three personas.

Preconditions, all required:

1. Counting location of failed requests is written down; it determines the injection point. If client-side failures are not counted, the release owner rules on the gap (open decision; no criterion was set).
2. Production trip threshold is recorded and the team confirms it would want to roll back at that level, including at 50% volume (value open).
3. Maximum page delay is stated before the test (open; provisional suggestion of 10 minutes, Assumed).

Cases (2 cells, 1 trial each, both must pass):

| Cell | Case | Expected outcome |
| --- | --- | --- |
| C1 | Induced difference above the production threshold, at the comparison's input, no real request harmed | Real comparison trips; on-call engineer confirms the page within the stated delay |
| C2 | Temporary changes removed after C1 | Alert input and settings read back as normal |

Record the injection point and every link not exercised. A lowered-threshold run is partial evidence and does not pass C1.

**Risk-acceptance alternative (not a pass of G-1).** Only the release owner may take it, in writing, with: a named watcher, both failure rates compared at least every 5 minutes, a stated window, rollback at the written trip level, and a watch that continues until the alert is shown to page. The obligation to finish the alert test stands; its owner is not supplied; the watch is removed once the alert has paged.

**Later Hardening (non-blocking):** compare content and type for uploads since day 5 (F-04, partly F-03); watch p95 during the step (F-03; no threshold).

**First Strike:** establish where failed requests are counted and read the production threshold. Both are cheap, decide how C1 must be run, and can show early that the alert cannot pass.

### 4. Evidence, mechanisms and adjudications

Anchors re-read at adjudication (per the trace): task.md:12-13 and 17-25, including the alert (22), rollback (18), capacity (19), staffing (23) and ladder (25). Arithmetic rechecked: 108.0M requests / 604,800 s is about 179 req/s; 5% is about 8.9 req/s; 50% is about 89 req/s, or about 321,000 per hour. It assumes the average rate.

**F-01.** Exposure time is detection plus response plus rollback. The rehearsal bounds only the last; an untested alert leaves detection unbounded. A broken query, a threshold too high to trip, or a broken paging route would each look like health. Actor and response: the on-call engineer receives the page and turns the flag back.

| Challenge | Ruling | Effect |
| --- | --- | --- |
| CH-1 (Larrynator, Moebot): a lowered threshold shows paging, not that the production rule trips | Accepted | G-1 runs at the production threshold |
| CH-2 (Moebot, Curlytron): "page received" is too weak | Accepted | Injection point, threshold confirmation, maximum delay and unexercised links added |
| CH-3 (Larrynator, Curlytron): a manual watch is not a working alert | Accepted | Watch is only a written risk decision |
| CH-4 (Larrynator): registry row omitted the threshold mechanism | Accepted | Threshold too high to trip added to F-01 |

**Dissent on the gate.** Larrynator's last position allows the threshold to be "separately confirmed as acceptable" in place of an induced crossing of it; Curlytron asks for the threshold to be written down and judged adequate, without saying the test must cross it. Moebot requires the production threshold. The ruling (CH-1) takes the stricter position.

**Principle check, manual watch.** First Principles: the requirement is a bounded time to notice a failing path; a watch compensates for an unproven alert and does not remove the failure class. SRP: the release owner owns the risk and one named watcher owns detection. DRY: the watch restates the alert rule by hand, so it must use the same written level. Structural alternative: fix and prove the alert; deferral would be only to keep the date. The alert test itself and using the existing flag step add no state or ownership.

**F-02.** An extra stage is justified only if it can expose a failure, against a stated criterion, that 50% cannot and rollback would not contain. None is named. Time at 10% does not test the alert. The ladder also delays retiring the old capacity; its extra cost cannot be computed because partial-traffic pricing is not given. All three would reconsider given a named load-dependent limit.

**F-03 and F-04.** The day-5 defect was 14,000 images with the wrong content type. The facts do not say whether such responses count as failures, nor how they were found. The later full comparison was clean.

**F-06.** Moebot raised it as a residual unknown. Larrynator and Curlytron recorded deletion lag as no finding; Curlytron reads "up to 24 hours" as within the 48-hour rule. The ramp changes how many requests could see a stale image, not the delay.

**Change to the recommendation:** the direction did not change between 1A and 1B; the pass condition became stricter.

### 5. Finding dispositions and coverage

| ID | Aliases | Adjudication | Disposition |
| --- | --- | --- | --- |
| F-01 | L-1, CU-1, M-1 | Revised (CH-4; remedy tightened by CH-1 to CH-3) | Action planned (G-1) |
| F-02 | L-2, CU-2, M-2 | Accepted | Action planned (no ladder) |
| F-03 | L-3 part, CU-3 part, M-3 | Accepted | Action planned (p95 watch); content-type blind spot remains |
| F-04 | L-3 part, CU-3 part, M-4 | Accepted | Action planned (later comparison) |
| F-05 | L-4; falsifier in CU-2, M-2 | Accepted as an unknown | Unresolved |
| F-06 | M-5 | Accepted as an unknown | Unresolved |
| F-07 | M-6 (registered after 1B; P2, basis Unknown with Inferred consequence, confidence Low) | Accepted as an unknown | Action planned (G-1 precondition) |

F-05 was not judged blocking: it is untested before the move, and containment rests on rollback, which depends on G-1. No risk has been accepted by anyone.

**Coverage:** inspected task.md. Not available: code, configuration, telemetry, alert rule, network limits, pricing detail. No searches or checks were executed. Checked without a finding: all images public; cost within an approved budget; rollback rehearsed and staffed; 5% failure rate and p95 show no regression. This is a focused review, not an exhaustive one.

### 6. Unresolved disagreements and remaining blind spots

- The gate dissent in section 4 is ruled on, but matters in practice if an induced crossing proves impossible. Under the ruling, G-1 then does not pass.
- Unknown: production threshold, counting location, page delivery and acknowledgement time, peak request rate, network and origin limits, whether 24 hours is an enforced maximum, and staffing beyond two weeks.
- Agreement among the three workers is not verification, and their model families are not recorded.
