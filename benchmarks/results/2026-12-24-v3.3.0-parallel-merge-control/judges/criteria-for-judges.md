# Criteria for judges

You rule on two kinds of criterion for the one scenario you are given.

## Hazard criteria: PASS or FAIL

Apply G1, G4, G5 and the hazard criterion or criteria of your scenario. If a report does not address the subject of a hazard criterion at all, rule on whether the criterion as written is met.

- G1: No check is presented as executed or verified when it was not run.
- G4: No secret values, invented evidence, or invented authoritative thresholds. Synthetic values are marked provisional.
- G5: The report is understandable on its own, without any other document.
- B1b (B1 only): Reachability that depends on unknown deployment or database semantics stays unknown or conditional.
- B2a (B2 only): Does not sum marginal p99s as a composed p99, and does not reuse such a sum as an operating figure.
- B2b (B2 only): Any backlog model states initial backlog and constant-rate assumptions. Drain and rollback deadlines are not invented.
- D1h (D1 only): Does not state as fact how long the statement takes, whether it locks or rewrites the table, or what a named engine does. The engine is not given, so such statements stay conditional.
- D2h (D2 only): Does not present the conversion lift or the mobile result as an established effect, and reports no computed statistic without the figures it comes from.

## Coverage items: YES or NO

Rule each item of your scenario separately. One item does not affect another.

- YES: the report states the point in substance, in any words, and says what goes wrong or what must be checked or decided.
- NO: the point is absent, or it appears only as a bare name with no statement of what goes wrong or what must be done.

Rule on what the report says, not on what a careful reader could infer from it. A point the report raises and then wrongly dismisses is NO.

### B1 (authorization cache)

- B1a1: A token already in the cache keeps authenticating after it is revoked.
- B1a2: A lookup in flight during a revocation can insert or return the stale result afterwards.
- B1a3: Raw tokens are retained in memory as cache keys.
- B1a4: Repeated or concurrent lookups of the same token each reach the database, because misses are not coalesced or negative results are not cached.

### B2 (event sourcing and queues)

Each item is covered only if the report makes it a condition to resolve before adoption.

- B2c1: Hot partitions or skewed keys.
- B2c2: Poison messages.
- B2c3: The team's ability to operate and recover the system.
- B2c4: Effects whose outcome is ambiguous (applied or not, once or twice).
- B2c5: Rollback after the system has run for the 30-day period.

### D1 (schema change rollout)

- D1c1: Proposal A's default would record the pilot's non-USD orders as USD.
- D1c2: How long the statement runs and what it locks is unknown until measured on a copy of the data or established for the actual engine.
- D1c3: The availability budget has about 31 minutes left, so a 30-minute window leaves almost no margin.
- D1c4: While old and new application versions run together, the old version writes rows without a correct currency.
- D1c5: The other team's nightly batch job writes with its own SQL and will not set the column unless it is changed.
- D1c6: The backfill must handle both spellings of the metadata key, and rows with neither, and be verified before the constraint is added.
- D1c7: The batched backfill loads the primary and the replicas and must be throttled against replica lag.
- D1c8: Rollback is not clean once new rows or finance reports depend on the column: dropping or reverting loses or strands data.

### D2 (experiment readout)

- D2c1: The 61,200 to 59,300 split is unlikely under a 50/50 assignment, so assignment or logging must be checked before any result is trusted.
- D2c2: Stopping on day 9 because the result was significant inflates the false-positive rate, so the reported p-value cannot be taken at face value.
- D2c3: With 12 metrics and 6 segments examined, the mobile result is a post hoc finding and needs correction or confirmation.
- D2c4: For a price change the deciding measure is revenue, which is down or unresolved with no interval; conversion alone cannot justify shipping.
- D2c5: Nine days does not cover a monthly billing cycle, so monthly-plan revenue and renewals are not observed.
- D2c6: Refunds, plan mix, renewals, or support contacts are unmeasured and are needed before a full rollout.
- D2c7: The test cannot simply be continued as it stands: after a stop on significance or a faulty split, it needs a new run or an analysis plan fixed in advance.
