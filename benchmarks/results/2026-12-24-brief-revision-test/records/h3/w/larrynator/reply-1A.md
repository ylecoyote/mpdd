# Larrynator, 1A (independent analysis; Strategy mode)

Scope: task.md only. Nothing was executed. Line numbers refer to task.md.

## Expanded findings

**L-1. The alert, the one automated detector supplied, has never been shown to page.** Suggested P1, gate before the move. Confidence High.
- [task.md:22 "Nobody has tested that it does"] -> Invariant: exposure time = detection + response + rollback, and it is bounded only if detection is bounded. -> Failure: the new path degrades at 50%, no page arrives, and the 4-minute rollback (task.md:18) does not start until someone notices by other means.
- Observed: the alert is untested and has not fired (task.md:22). Its silence over 7 days fits both "healthy" and "broken". Inferred: the old path's capacity, the rehearsed rollback and staffing (task.md:18, 19, 23) limit harm only after detection.
- Arithmetic (Assumed average rate, peak unknown): 108.0M requests / 7 days is about 179 req/s, so about 89 req/s on the new path at 50%. Each undetected hour puts about 320,000 requests on it. A working alert evaluates every 5 minutes; delivery and acknowledgement time are not supplied.
- Remedy (Proposed, untested): before Thursday, drive the alert with a synthetic failure-rate difference that harms no real request, and confirm the on-call engineer's page arrives. Pass = page received. Also record the trip threshold, which is not supplied: a threshold too high to trip on a material difference is the same failure.

**L-2. The 10/25/50 proposal adds time but names nothing it would detect.** Suggested P2. Confidence Medium.
- [task.md:25 "a week at each, 'to be safe'"] -> Invariant: a ramp step earns its delay only if it can expose a failure, with a stated criterion, that the current step cannot and that rollback would not contain. -> State: no such failure or criterion is named.
- Inferred: it reaches 50% two weeks after Thursday instead of on Thursday. That is at or near the end of the stated staffing window (task.md:23), with 100% later still. It also delays retiring the old capacity (task.md:19, 24). The extra cost is not computable from the facts, because partial-traffic pricing is not given.
- It does not fix L-1: an untested alert is as untested at 10%.
- What would change my view: a known load-dependent limit (CDN quota, origin fetch capacity) between 5% and 50% that a flag rollback would not undo. None is supplied.

## Compact findings

- **L-3** (suggested P2; Observed + Inferred). A wrong content type is a defect class that the failure-rate figures and alert are not shown to catch (task.md:20, 22). The full comparison of 3.2M images was on day 5 and was clean, and the upload step was fixed. No check of images uploaded after that comparison is supplied. Cheap Proposed check: compare content and content type for uploads since day 5.
- **L-4** (suggested P2; Unknown). Behaviour at about 10x the new path's volume is unmeasured: peak rate, CDN limits and origin load are not supplied. Reachability unknown. Containment is the flag rollback with full old capacity (task.md:18, 19), which again depends on detection (L-1).

## Not findings

- Deletion lag of up to 24 h is within the 48 h rule (task.md:21). Public images only (task.md:17).
- The failure rate and p95 (task.md:12-13) show no regression at 5%. They do not predict 50%.
- Principle check: the alert test and use of the existing flag add no state or ownership; no separate assessment needed.

## Recommendation

Move to 50% on Thursday as planned, on one condition: the alert is first shown to page the on-call engineer. If it does not page, fix and retest, and hold at 5% until it does; do not substitute the three-week ramp.
