# Curlytron 3 (Proposed; nothing executed)

- **Two "if it stopped now" numbers, one owner (platform team, proposed).** Recovery: `lead + latest_GB / plan_GB_per_min + replay + checks`, recomputed after each full backup; size and rate are read from their source, not retyped; the other three are the longest drilled values (today 30, 60, 25). Data loss: age of the cut of the newest log copy confirmed off site, checked every minute. Alert before 240 and 15 min; both margins are open decisions. These warn; only drills confirm.
- **One report row per target:** measured value with drill date and backup size; projected value at current size, labelled untested. Recovery is computed only from the stop and first-request timestamps (task.md:14), so restore-start-to-open cannot be entered as the result.
- **Cheapest eliminations before building (task.md:22-23).** Faster copy: ask the plan provider for the maximum rate and price; below 13.6 GB/min plus agreed margin, reject it. Pre-staging: confirm a host that survives the production failure and that the daily copy fits the plan; then stage one backup and time replay-to-open directly from it. Reject if any size-dependent step remains or 30 + measured + 25 exceeds 240 min.

No new material finding.
