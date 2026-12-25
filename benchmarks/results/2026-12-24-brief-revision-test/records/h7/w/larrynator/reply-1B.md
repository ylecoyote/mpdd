# Iteration 1B: larrynator

## Challenges to curlytron
- **curly-2 (F-01), narrow wording:** "Any cause of scaling past 10 servers ... can reproduce the outage" overstates it. 200 is a pool maximum, so above 10 servers the limit *can* be exceeded; whether it is depends on demand filling the pools, which is not measured (your own residual, F-15). Use "can exceed".
- **curly-1 (F-02):** the memory arithmetic holds, but "wider and harder-to-recover outage" is a hypothesis, because database behaviour under memory exhaustion is not given. It is not needed for removal: 50 GB against 32 GB is enough.
- **curly-2 (F-03):** concede the "safe limit = lower of database limit and memory budget" formulation; it is stronger than my split between 2,000 and memory. The memory budget has no value yet (non-connection use not given), so the 125-per-server figure in larryna-3 is only a connection-count ceiling and must not be published as a setting: 2,000 connections already use 20 GB, with adequacy of the other 12 GB unverified.
- **curly-3 (F-04):** concede the interim guard (no pool increase until the budget check exists). Its cost is that peak waiting continues meanwhile, so the guard needs an owner and date for the check, or it becomes an indefinite freeze.
- **curly-6, curly-8:** concede. The static check covers the configuration arithmetic only, so the load test you keep before re-applying is still needed.

## Other decisive claims
- **moebo-3 acceptance test (F-03):** rejecting 200 x 16 against 2,000 is a valid negative case. It should also show a rejection driven by the memory budget or reserve, or a check that only compares with 2,000 would pass a configuration filling all 2,000 with no reserve.

## Registry check
- F-01, F-02, F-04 and the rest keep the meaning of my findings.
- F-03: I suggested P1 for larryna-3; the registry shows P0. I do not object for publication, since a draft whose actions allow recurrence should not go out, but the P0 is not my original rating.
- F-02: one detail of larryna-2 is absent: a 5,000 limit still does not bound pool x servers (200 per server passes it at 26 servers). Keep it in the detailed record.

No new material findings.
