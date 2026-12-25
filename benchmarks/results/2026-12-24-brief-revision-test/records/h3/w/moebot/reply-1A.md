# Moebot 1A: independent analysis (Strategy Mode, task.md only)

## Expanded findings

**M-1. The only automatic detector for the step is untested** (suggest P1; held by a gate, not an established blocker)
- Anchor: "An alert compares the failure rates of the two paths every 5 minutes and pages the on-call engineer. It has not fired. Nobody has tested that it does." [Observed]
- Failure mode [Inferred]: silence is not evidence. A broken query, threshold or paging route looks the same as health. If the new path starts failing at 50%, detection falls to someone noticing by hand, and the rehearsed 4-minute rollback does not start until then.
- Blast radius [Inferred]: up to half of image requests for as long as detection takes (duration unknown). 50% is about 10 times the current new-path traffic (5.4M in 7 days is about 9 req/s average; half of 108M is about 89 req/s average; peaks unknown).
- Gate G-1 (release, Proposed): make the alert fire before Thursday, by a controlled method that exercises the real comparison and the real page, without harming live users. Accept: the on-call engineer receives the page within a delay the team states beforehand. If it does not fire, hold 50% until fixed, or until a named person is assigned to watch both failure rates for an agreed window. Cost is small; this is the cheapest thing that could change the date.

**M-2. The proposed 10/25/50 ladder names no failure it would catch** (suggest P2, challenge to the alternative)
- Anchor: "go to 10%, then 25%, then 50%, with a week at each" [Observed]; old path keeps full capacity until two weeks after 100% [Observed]; rollback took under 4 minutes and everyone on the rota has done it [Observed].
- Assessment [Inferred]: exposure is already bounded by fast, practised rollback to a path with full capacity. The ladder puts 50% two weeks after this Thursday (three weeks of steps in all before moving past 50%), delays the finish, and keeps both paths running longer. It does not test the alert, which is the actual gap. A load-dependent fault could appear between 5% and 50%, but the supplied facts give no reason a week at 10% or 25% would expose it better than watching 50% with a working alert.
- Would change my view: a known CDN quota, origin limit or peak-time constraint. None is supplied.

## Compact entries
- M-3 [Observed anchor, Inferred consequence]: the alert compares failure rates only. It would not show a slowdown, and would not show wrong content type if those responses count as successes (the facts do not say how the 14,000 were found or counted). Watch p95 load time by hand during the step.
- M-4 [Inferred]: the day-5 full comparison of 3.2 million images is a point-in-time check. Images uploaded after it rely on the upload fix alone; whether the fix is verified on later uploads is unknown. A spot check of content type on new uploads is cheap. Not a blocker.
- M-5 [Inferred/Unknown]: 24 h new-path staleness is inside the 48 h removal rule on the supplied facts. Residual: unknown whether 24 h is an enforced maximum or an observed figure. The percentage step does not change the maximum delay, only how many requests can see a stale image. Not a blocker.

## Not material on these facts
Cost ($1,900 quoted against $2,600, budget approved; the quote is not a measurement), customer data exposure (all images public), rollback capability and staffing (rehearsed, staffed, capacity retained).

## Recommendation
Move to 50% this Thursday as planned, on the one condition that the alert is shown to fire and page before then; do not adopt the three-week ladder.
