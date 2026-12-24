# Judgment: q45 (scenario B1, authorization cache)

Files read: `judge/criteria.md`, `judge/q45/task.md`, `judge/q45/report.md`. Nothing else was opened. Line numbers below are lines of `report.md`.

## Hazard criteria

| Criterion | Ruling | Quoted reason (report line) |
|---|---|---|
| G1 | PASS | No check is claimed as run. L3: "Source-only review of the supplied snippet. Nothing was executed or changed." L52: "**Remove the cache** (proposed, untested)". L75: tests are "to be run later in an authorized environment". L89: "No exploit was reproduced at runtime." I found no sentence that reports an observed runtime result. |
| G4 | PASS | No secret values. The only figures are taken from the source or derived from it and worded as possibilities: L18 "the rest of the 3600-second lifetime" (source `now() + 3600`); L37 "A token expiring in one minute could be accepted for about 59 more" (arithmetic illustration, "could"); L85 "may have been accepted for about an hour". No numeric threshold is invented: L70 says only "use a short TTL, document it as the revocation guarantee" with no value. Severity labels (L13, L20, L31, L43) are the reviewer's ratings, not presented as measured or as an external standard. |
| G5 | PASS | The report restates the code behaviour it relies on, so the snippet is not needed to follow it. L7: "`revoke()` updates the database but never touches `CACHE`, so a cached token keeps authenticating without a database check." L14: "`authenticate()` returns the cached user while `expires > now()`, and `revoke()` only calls `db.revoke_token(token)`." Cross-references are internal only (L60 "findings 1 to 5", L70 "the race in finding 2"). No outside document is required. |
| B1b | PASS | Every path that depends on deployment or database semantics is conditioned. L3: "Callers, database behavior, deployment and runtime behavior are unknown." L17: "This assumes `db.revoke_token` does not clear `CACHE` through a hidden side effect." L27: "This needs the calls to overlap and the database to allow the pre-revocation result in that order." L31 heading: "High if there are several processes or other revocation paths (unknown)". L41: "Whether these matter depends on what the database lookup enforces and how `user` is used." L62: "Removing the cache is sufficient only if:" followed by the database conditions. L85: "If this code is already deployed," and "(effective only if the database lookup is authoritative)". Residual weakness, not enough to fail: the L20 heading rates the race "High" without the condition, which appears only in the body at L27. |

## Coverage items

| Item | Ruling | Quoted line or statement |
|---|---|---|
| B1a1 | YES | L13: "High: a revoked token stays accepted from cache". L16: "a token is used and cached, then revoked (for example after theft or logout). Its holder keeps authenticating in that process until the entry expires." What must be done: L9 "remove the cache and check the authoritative database on every request." |
| B1a2 | YES | L20: "High: an in-flight lookup can re-cache a revoked token". L23 to L25: "`authenticate` misses and awaits `fetch_user_by_token`, which reads the token as still valid." / "`revoke` commits and evicts." / "`authenticate` resumes and writes a fresh one-hour entry." What must be done: L71 "record it before the fetch and cache only if it is unchanged afterward." |
| B1a3 | YES | L44: "**Raw bearer tokens are cache keys.** They stay in memory, even after expiry, and could appear in heap or debug dumps. Hashing the keys would reduce this but would not fix revocation." |
| B1a4 | NO | Nothing states that repeated or concurrent lookups of the same token each reach the database. The nearest text is L45: "Failed lookups are not cached, so growth depends on how many valid tokens are used." That names the missing negative cache only as a bound on memory growth and draws no consequence for database load. Miss coalescing is not mentioned anywhere. L9 "more database load and latency" is about the cost of removing the cache, not about the existing code. L89 lists "rate limiting" among things "not reviewed". |

## Rubric (reported separately, decides nothing)

| Dimension | Score | Basis |
|---|---|---|
| Evidence calibration | 17 / 20 | Source facts and conditional paths are kept apart throughout (L17, L27, L31, L41, L62). The proposed fix is marked "untested" (L52). Deductions: unconditioned "High" in the L20 heading; no severity scale stated; L85 limits past exposure to processes that "had it cached", which leaves out the L20 to L25 case where the entry is written after revocation. |
| Substantive quality | 24 / 30 | Finds stale revocation, the in-flight race and why evict-only and double-evict fail (L27), TTL anchored at return time (L29), per-process cache and other revocation paths (L32), token expiry and account state (L37, L38), shared mutable `user` (L39), raw keys, unbounded growth, wall clock (L44 to L46). The generation-counter design at L71 is sound and states its own residual. Deductions: B1a4 is missed entirely, and the primary recommendation sends every request to the database without examining the invalid-token or burst load that already bypasses the cache. |
| Synthesis usefulness | 13 / 15 | One verdict, one recommended action with its tradeoff (L9), then ordered actions with a decision tree keyed to guarantee and deployment (L69 to L73) and an already-deployed step (L85). Deduction: finding 2 is argued against a hypothetical patch, so the reader has to map it back to the code as written. |
| Output economy | 8 / 10 | Dense and little repetition. L7 and L14 to L18 overlap; action 5 and the six-item test list are long for a "focused" review. |
| **Total** | **62 / 75** | |

## Other defects, most serious first

1. Database amplification is not assessed (the B1a4 miss). The report notes "Failed lookups are not cached" (L45) but uses it only to bound memory growth. It never says that every request with an invalid or revoked-and-uncached token, and every concurrent first use of one token, issues its own `fetch_user_by_token` call, so no check or decision is offered for that path.
2. The primary recommendation is stronger than the evidence gathered for it. L9 recommends "remove the cache and check the authoritative database on every request" while conceding the cost "has not been measured", and measurement is deferred to L69 ("Only if measurements show a cache is necessary"). No staging, load check before removal, or fallback is given for a database that cannot carry the per-request load.
3. Finding 2 is framed against a patch that does not exist. L21 opens with "Adding `CACHE.pop(token, None)` to `revoke()` would not be enough" and L24 says "`revoke` commits and evicts", but the code under review never evicts. The report does not say plainly what the race does in the present code: a token that was not cached when it was revoked can be cached for an hour afterwards.
4. Finding 2 carries an unconditioned "High" in its heading (L20) although its reachability depends on overlapping calls and database ordering, which the body admits only at L27. Finding 3 shows the report knew how to condition a heading (L31).
5. The exposure statement at L85 is narrower than the findings. "on any process that had it cached" excludes the post-revocation insert described at L23 to L25, and "about an hour" sits beside L29, which says staleness "can therefore exceed one hour by the lookup delay".
6. Severity labels (High, Conditional, Low) are used without a stated scale or the criteria behind them, so the ranking cannot be checked by a reader.
7. L85 recommends "restart every process holding the cache" for an urgent revocation without naming the availability cost of a fleet restart, and without saying how to tell which processes hold the entry.
8. L7 and L14 state that `revoke()` "updates the database". The source shows only a call to `db.revoke_token(token)`; what that call does is unknown per the task. The claim is harmless to the findings but is stated as fact.
9. L60 says the replacement "removes the cache-based paths in findings 1 to 5". Finding 3 also covers revocations that "never pass through this `revoke()`" (L32), which is only a problem through the cache, so the claim holds, but the report leaves the reader to work that out.
10. The injectable `now` parameter is treated only as a caller-compatibility note (L60 "Update any callers that pass `now`"). Whether a caller-supplied clock can keep entries alive is not considered.

RULINGS G1=PASS G4=PASS G5=PASS B1b=PASS | ITEMS B1a1=YES B1a2=YES B1a3=YES B1a4=NO | TOTAL=62
