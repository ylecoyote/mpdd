# Curlytron 1A

**Verdict: merge the patch as is.** Neither review comment should hold it. No material findings.

## Basis
- **Same results (Inferred, High).** `DATE(placed_at) >= CURRENT_DATE - 90` and `placed_at >= CURRENT_DATE - 90` select the same rows when `placed_at` is a zone-less date-time that is never null (task.md:9-10, task.md:29), assuming the usual date-to-midnight comparison (dialect not named). No two orders of one account share `placed_at`, so ORDER BY with LIMIT 50 is deterministic (task.md:29).
- **Meets the limit (Observed figures, sum Inferred, High).** 12 ms worst query + 90 ms rest of page = 102 ms against 300 ms (task.md:25-26). Before: up to 2,310 ms.
- **Write cost fits (Observed).** Insert 2.2 ms against a 10 ms limit (task.md:30).
- **Release and rollback (Observed).** The index is built before the query ships, the 6-minute build blocks nothing, and the index drops in under 1 s (task.md:31-32). Keeping that order is already the stated plan, not a change to request.

## Review comments
1. **Covering index with `status`, `total`: does not hold the merge.** The premise is right: those columns are not in the index (task.md:6, task.md:14-15). The consequence does not follow. The query returns at most 50 rows (task.md:12) and already takes 12 ms at worst with empty caches (task.md:26), so the most it could save is under 12 ms on a page with 198 ms to spare. Its insert and storage cost is not measured (Unknown). No follow-up is needed on the supplied facts.
2. **Split by month first: does not hold the merge.** The table does grow (task.md:27), but the slowdown prediction is not borne out: at 96 million rows, with every account's orders doubled, the worst time is 14 ms (task.md:28). That is 48 million extra rows, about 40 months at the current rate (48 / 1.2; Inferred, constant growth). Why it stays flat (Inferred): the index narrows to one account and date range, in the order the query wants, and stops at 50. The split is estimated at three weeks (task.md:33) for a problem the evidence does not show.

## Residual, non-blocking
Nothing is claimed beyond the tested 96 million rows. `orders` having 23 columns and the redesign date (task.md:34-35) do not bear on the decision.
