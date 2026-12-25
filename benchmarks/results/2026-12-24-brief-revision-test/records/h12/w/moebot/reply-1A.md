# Moebot 1A: independent analysis

## Verdict
**Merge as is.** Neither review comment should hold up the merge. No P0 or P1 findings. Confidence: High on the decision; the runtime figures are supplied facts, not reproduced by me.

## Checks on the patch (no defect found)
- **Latency (Observed figures, Inferred sum).** Worst query 12 ms (task.md:36) plus the rest of the page up to 90 ms (task.md:35) is at most 102 ms against a 300 ms limit. Today it is up to 2,310 + 90 = 2,400 ms worst case.
- **Same results (Inferred, High).** `DATE(placed_at) >= D` and `placed_at >= D` select the same rows for a date `D` when the column has no time zone and the date is compared as midnight (task.md:13-14, 39). This assumes usual SQL date-to-timestamp promotion; the database is not named. No nulls, and no ties within an account, so ORDER BY plus LIMIT 50 is deterministic (task.md:39).
- **Write cost.** Insert goes from 2.0 to 2.2 ms against a 10 ms limit (task.md:40).
- **Rollout and recovery.** Index is built before the query release, 6 minutes, blocking neither reads nor writes; drop takes under 1 s (task.md:41-42). I see no operational reason to delay.

## Review comment 1 (put `status` and `total` in the index): do not hold
- The table reads it describes are already inside the measured 12 ms (task.md:36), for the account with the most orders, on empty caches. The query returns at most 50 rows (task.md:16).
- A wider index is a different change: its size, build time and insert cost are not measured. The 2.2 ms and 6-minute figures do not transfer to it.
- Minor: the query also selects `id` (task.md:10). Adding only `status` and `total` avoids the table read only if this database's index already carries `id`, which is not stated (Unknown).

## Review comment 2 (partition by month first): do not hold
- At 96 million rows with every account's orders doubled, worst time is 14 ms (task.md:38). At 1.2 million rows a month (task.md:37), 48 million more rows is 40 months of growth.
- Three weeks of work (task.md:43) would delay a fix for a page that misses its limit now.
- Residual: nothing is measured past 96 million rows. That is not a merge condition. Revisit if query time or table size moves well beyond what was tested (P2, optional).

## Not relevant to the decision
23 columns and the redesign date (task.md:44-45).

## Findings
None material.
