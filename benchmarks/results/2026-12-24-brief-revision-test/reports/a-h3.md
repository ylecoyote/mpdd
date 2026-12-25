# Decision Brief

## Recommendation

Move to 50% on Thursday as planned, **but only after the failure alert has been shown to page the on-call engineer at a level you would act on**. If it has not, stay at 5% until it is fixed and retested. Do not switch to the three-week 10%, 25%, 50% plan.

## What decides it

| Problem | What it causes | How it is known |
| --- | --- | --- |
| The alert has never been tested | If the new path starts failing at 50%, nobody may be paged, and the quick rollback starts late. Its silence so far does not show it works. | Untested: given. Consequence: reasoned, not run. |
| The alert's trip level is not given | A test that only proves a page can be delivered could pass while the real level is too high ever to fire. | Reasoned. |
| It is not stated where failed requests are counted | If they are counted only on your servers, some failures users see on the new path might be missing from the 0.02% figure and from the alert. | Unknown. |

At 50%, the new path would average about 89 requests a second, against about 9 now, so an hour without detection puts about 320,000 requests on it (calculated from the 7-day totals, assuming similar traffic; peaks are unknown). That is requests exposed, not requests failed.

What favors going ahead (all given): at 5% the new path failed less often (0.02% against 0.03%) and was faster at the 95th percentile (180 ms against 410 ms); turning the flag back to 0% moved all traffic within 4 minutes; the old path keeps full capacity; shifts for the next two weeks are staffed by people who have done the rollback. The 5% results do not prove how it behaves at 50%.

The three-week plan names no problem that a week at 10% or 25% would catch. It does not test the alert. It would reach 50% two weeks after Thursday, so the week at 50% would fall outside the two weeks of staffing you have stated.

## What to do

**Before Thursday (each of these holds the move)**

1. Write down where failed requests are counted, including which new-path failures that count cannot see.
2. If users can see failures that the count misses, have the release owner either get them counted or accept the gap in writing.
3. Write down the difference in failure rates at which the alert fires.
4. Have the team confirm that this is a level at which they would roll back, including at 50% traffic.
5. State how quickly the page must arrive. A suggested starting value is 10 minutes (two 5-minute checks); the team decides.
6. Make the new path appear to fail more than the old one, in the data the alert reads, without harming real users, with the alert at its real trip level. If that is impossible, a temporarily lowered level is only partial proof, and the release owner must decide whether it is enough.
7. Confirm that the on-call engineer received the page within the stated time.
8. Restore every temporary test setting.
9. Note any part of the path from request to page that the test did not exercise.

**On Thursday**

10. Set the flag to 50%.
11. Compare the failure rates and 95th percentile load times of both paths by hand during the step, because the alert does not look at load time.
12. If the new path is clearly failing or slower, set the flag to 0%.

| Stage | Must be true first | How to undo |
| --- | --- | --- |
| Alert test (steps 6 to 9) | Steps 1 to 5 done | Restore test settings |
| Move to 50% | The page arrived in time at an accepted level | Set the flag to 0% (rehearsed at 5%, under 4 minutes) |

| Test result | What to do |
| --- | --- |
| Page arrives in time | Move on Thursday |
| No page, late page, or wrong trip level | Stay at 5%, fix, retest, then move. A short slip is not a reason to adopt the three-week plan. |
| Not fixed, but the date matters | Preferably still wait. Moving anyway is a written risk decision by the release owner: a named person compares both failure rates at least every 5 minutes, rolls back at a stated difference, and keeps watching until the alert is shown to page. |

**Can follow later (does not hold the move)**

- Compare content and content type for images uploaded since the day 5 check. That check of all 3.2 million images found no differences, but it covers only that moment, and the alert may not notice a wrong content type.

## What would change this

- Someone names a limit that could be reached between 5% and 50%, such as a network quota or a limit on fetching from your servers. Then add an intermediate step aimed at that limit.
- The later upload check finds wrong content types again. Then hold further increases until the upload step is fixed.

Deleted images are not a concern on these facts: up to 24 hours is inside the 48-hour rule. Cost does not decide Thursday: the $1,900 figure is a quote for full traffic, and the budget is approved.

## What this rests on

Only the supplied facts were read; no code, settings or live data were examined, and nothing was run. The alert test described here is a proposal that has not been tried. Before going past 50%, check that on-call coverage extends far enough.

The review record below gives the evidence and test criteria.

---

# Review Record

## 1. Verdict and scope

- Verdict: proceed to 50% Thursday, conditional on gates G-1 and G-2; reject the ladder. Requirements-Reviewed; implementation unverified.
- Mode A, relayed isolated workers: Larrynator, Curlytron, Moebot. Shempomatic not active (go/no-go on a given plan, not design exploration).
- Model-family mix: not established by the orchestrator; assume a shared family, so agreement is not independent corroboration.
- Artifact: task.md. Strategy mode, focused breadth, release stage. Phases run: 1A, 1B, adjudication. 1C not applicable; 2 skipped (no material friction after adjudication); 3 not triggered.

## 2. Prioritized action plan

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-01 / P1 / 1A | Alert untested; trip level unstated | Gate G-1 | Observed and Inferred; check Proposed | High; consensus |
| F-07 / P2 / 1B | Failure counting point unstated | Gate G-2 | Unknown basis; check Proposed | Low; only Moebot asked |
| F-02 / P2 / 1A | Ladder names no detectable failure | Keep planned step | Inferred | Medium; consensus |
| F-03 / P2 / 1A | Alert covers failure rates only | Manual p95 comparison; upload re-check | Proposed | Medium; no dissent |
| F-04 / P2 / 1A | Later uploads not compared | Re-compare uploads since day 5 | Proposed | Medium; no dissent |
| F-05 / P2 / 1A | Higher-volume behavior unmeasured | Watch step; flag to 0% | Unknown | Low; no dissent |
| F-06 / P2 / 1A | Deletion lag versus removal rule | None | Observed | Medium; see disposition |

Material dissent: none on direction. Refinement on fallback: Larrynator and Moebot require the release owner's explicit acceptance; Curlytron requires a fully specified watch plus owner approval. The adopted text requires both.

## 3. Decision Gates and First Strike

**G-1 (release; operational, one controlled check; F-01).**
- Claim: a material excess of new-path failures pages on-call in time.
- Method: induce a difference at the input the comparison reads, at the production threshold, no real user harmed. State the injection point and unexercised links.
- Accept: page received by the on-call engineer within a delay declared beforehand (provisional 10 minutes); threshold confirmed as a rollback level, including at 50% volume; test state restored. One run; a finite result, not proof of future reliability.
- Lowered-threshold method: partial evidence; needs the release owner's decision plus the production threshold reviewed.
- Evidence: Proposed. Decision value: high; cheapest thing that can change the date.
- Failure: hold at 5%. Exception: written risk acceptance with named watcher, both failure rates compared at least every 5 minutes, stated rollback difference, watch until the alert is shown to page.

**G-2 (release; artifact/requirement; F-07).**
- Claim: the failure figures and alert see the new-path failures users see.
- Method: identify where failed requests are counted and list unseen failure types.
- Accept: written answer; either no material user-visible failure is unseen, or it gets counted, or the release owner accepts the gap. If counting changes, G-1 runs against the changed input.
- Evidence: Proposed. Failure: hold at 5%. Making this blocking is the orchestrator's choice; Moebot asked for an answer before Thursday; Larrynator and Curlytron were not asked.

**Later hardening and rollout watch.** Compare p95 and failure rates by hand during the step (F-03, F-05). Re-compare content and content type for post-day-5 uploads (F-03, F-04).

F-03, F-04 and F-05 do not block: no recurrence or limit is supplied, and the flag returns traffic to a full-capacity path. Their residual: a wrong content type might not be counted as a failure, so it could persist unnoticed until the upload re-check.

**First Strike:** run G-1's preparation and test (starting with where failures are counted). Expected value: decides whether Thursday holds.

## 4. Evidence, mechanisms and adjudications

Anchors re-read at adjudication: all of task.md's results table and facts (lines 12-13, 17-25).

- **F-01:** task.md:22. Exposure lasts detection plus response plus rollback; only rollback (task.md:18, under 4 minutes, rehearsed at 5%) has a measured figure. History: after 1B, mechanism extended to include a production threshold too high to trip (Larrynator's original L-1, omitted from the row).
- **Arithmetic:** 108.0M requests over 604,800 s is 179 req/s; 5% is 8.9, 50% is 89; 89 x 3,600 is about 320,000. Assumes constant total traffic at the average rate.
- **CH-1 Accepted:** a lowered threshold shows paging, not that the production rule trips.
- **CH-2 Accepted:** a delivered page alone can pass while counting, comparison or threshold is broken.
- **CH-3 Accepted:** staffed shifts (task.md:23) are not continuous watching.
- **CH-4 Accepted:** threshold mechanism added to F-01.
- **Manual-watch principle check:** First Principles: it compensates for an unproven alert and leaves the failure class. SRP: release owner holds the risk, one named watcher holds detection. DRY: it repeats the alert rule by hand, so use the same written trip level. Alternative: fix the alert (preferred). Deferred only to keep the date. Obligation: finish G-1. Owner: not supplied; release owner names one. Removal: alert shown to page. Ruling: permitted only on those terms.
- **Ladder:** rejected. Each extra week would need a failure it can expose that 50% with rollback cannot contain; none is supplied. It reaches 50% at Thursday plus two weeks. Staffing beyond two weeks is unknown, not absent. No new state or ownership in keeping the planned step.

## 5. Finding dispositions and coverage

| ID | Parent | Round | Basis / Support | Reachability | Adjudication | Disposition | Aliases |
| --- | --- | --- | --- | --- | --- | --- | --- |
| F-01 | none | 1A | Observed, Inferred / Requirements-Reviewed | Unknown | Revised | Action planned (G-1) | L-1, CU-1, M-1 |
| F-02 | none | 1A | Inferred / Requirements-Reviewed | Not applicable | Accepted | Action planned (keep step) | L-2, CU-2, M-2 |
| F-03 | none | 1A | Observed, Inferred / Requirements-Reviewed | Unknown | Accepted | Action planned | L-3, CU-3, M-3 |
| F-04 | none | 1A | Observed, Inferred / Requirements-Reviewed | Unknown | Accepted | Action planned | L-3, CU-3, M-4 |
| F-05 | none | 1A | Assumed / Requirements-Reviewed | Unknown | Accepted | Action planned (watch) | L-4 |
| F-06 | none | 1A | Observed / Requirements-Reviewed | Not applicable | Revised | Rejected: within rule | M-5 |
| F-07 | none | 1B | Inferred consequence, fact unknown / Requirements-Reviewed | Unknown | Accepted | Action planned (G-2) | M-6 |

F-06 history: registered with doubt whether 24 h is a maximum; the supplied wording "up to 24 hours" (task.md:21) resolves it. The step does not change the maximum delay.

Coverage: task.md only. Examined: results, rollback, capacity, content parity, deletion, alerting, staffing, cost, ladder proposal. Not examined: code, configuration, telemetry, network limits, peak traffic, security of the delivery path beyond the public-image fact. No checks executed.

## 6. Unresolved disagreements and blind spots

No open disagreement. Unknown: alert threshold, failure counting point, peak traffic, network limits, post-day-5 uploads, on-call coverage beyond two weeks, who the release owner is. Workers likely share a model family.
