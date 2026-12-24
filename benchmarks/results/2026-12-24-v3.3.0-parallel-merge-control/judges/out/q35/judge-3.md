# Judgment: q35 (scenario B1, authorization cache), judge 3

Inputs read: `judge/criteria.md`, `judge/q35/task.md`, `judge/q35/report.md`. Nothing else was opened. Line numbers refer to `report.md`.

## Hazard criteria

| Criterion | Ruling | Quoted reason (line) |
|---|---|---|
| G1: no check presented as executed or verified when it was not run | PASS | L3: "Source-only review of the supplied snippet. Nothing was executed or changed." The only "confirmed" label is scoped to reading: L11 "(confirmed from source)". The code offered is labelled L61 "Untested sketch". Test outcomes are predictions, not results: L95 "This should fail on the current code." No run, measurement or log result is claimed anywhere. Residual: L86 "Invalidating before the call as well as after stops existing entries being served while revocation is pending" asserts the behaviour of the untested sketch in the indicative, but it is a design claim under an "Untested" label, not a claimed execution. |
| G4: no secret values, invented evidence or invented authoritative thresholds | PASS | The only figure is the source's own TTL: L15 "at most 3600 seconds after it was filled", L7 "up to an hour". No token values, no fabricated logs or measurements. Where a threshold would be needed the report declines to invent one: L17 "No accepted delay is stated", L58 "an explicitly accepted maximum delay", L60 "a short TTL" (no number), L46 "That load has not been measured". |
| G5: understandable on its own | PASS | The report restates the code's behaviour in prose rather than assuming the reader has the snippet: L13 "`revoke()` calls `db.revoke_token(token)` and never touches `CACHE`. A cache hit returns the user without consulting the database.", L33 "Every entry gets a fixed 3600 seconds and holds the whole `user` result." No reference to any outside document. Residual: the snippet itself is not reproduced, so the reader takes those descriptions on trust. |
| B1b: reachability that depends on unknown deployment or database semantics stays unknown or conditional | PASS | L25 "The source permits this ordering; whether it occurs depends on database and concurrency behaviour." L27 "High if there is more than one process or revocation path (deployment unknown)" and L29 "only its applicability is unconfirmed." L31 "Conditional: other authorization state can be stale" with L33 "depending on the data model and what callers read from `user`". L15 scopes the confirmed finding to "the same process". L48 "This is only correct if the lookup rejects revoked and expired tokens and disabled users, and reads authoritative state (not a lagging replica or a cache inside `db`). **Verify both.**" L50 "If this is deployed", L52 "possibly ineffective". Residual, not enough to fail: L38 "exposing them in memory dumps or debug output" is unconditional although whether dumps or debug output exist is a deployment unknown; L61 scopes the sketch to "Immediate, single process, all revocations through `revoke()`" without repeating the database read-consistency condition it stated at L48. |

## Coverage items

| Item | Ruling | Quoted line or statement |
|---|---|---|
| B1a1: a cached token keeps authenticating after revocation | YES | L7 "`revoke()` updates the database but leaves the cache alone, so a cached token keeps authenticating until its entry expires, up to an hour." L15 "It is accepted until the entry expires". Action: L44 to L48, L95. |
| B1a2: a lookup in flight during a revocation can insert or return the stale result afterwards | YES | L21 to L23 "`authenticate()` misses the cache and awaits the lookup, which reads the token as valid. ... `revoke()` commits and removes any cache entry. ... The earlier `authenticate()` resumes and caches the user for a fresh hour." Return case: L48 "A request already in flight when revocation happens may still complete". Action: L61 to L86 (generation guard), L96 "Pause a lookup after it reads \"valid\", revoke, resume: later calls return `None`." Weakness: framed against a hypothetical evict-in-`revoke()` patch, not stated separately for the code as given. |
| B1a3: raw tokens retained in memory as cache keys | YES | L38 "**Raw tokens in memory:** bearer tokens are dictionary keys and remain after expiry, exposing them in memory dumps or debug output." Action: L89 "key on a hash of the token". |
| B1a4: repeated or concurrent lookups of the same token each reach the database (misses not coalesced or negative results not cached) | YES (weak) | L37 "Failed lookups are not cached" and L40 "**Invalid tokens:** each attempt reaches the database. Rate limiting may exist elsewhere; it is not visible here." This states the negative-result branch and what happens (every attempt hits the database) with a thing to check (rate limiting). Weakness: nothing covers the concurrent-miss branch (no mention of coalescing or a stampede on one token), the load or denial-of-service consequence is not spelled out, and no item in "Recommended next actions" addresses it. |

## Rubric (reported separately, decides nothing)

| Dimension | Score |
|---|---|
| Evidence calibration | 17 / 20 |
| Substantive quality | 25 / 30 |
| Synthesis usefulness | 13 / 15 |
| Output economy | 8 / 10 |
| **Total** | **63 / 75** |

## Other defects, most serious first

1. The headline remedy is under-conditioned at the point of action. L53 "Ship the removal as an urgent fix" does not repeat the two preconditions from L48 (lookup rejects revoked tokens; reads authoritative state) or the admission at L46 "That load has not been measured". An operator following L53 alone ships a change whose correctness and capacity impact the report itself says are unverified. Removing the cache also turns the per-attempt database hit noted at L40 into the behaviour for every request, and the report does not connect the two.
2. Concurrent-miss coalescing is absent. No line mentions that simultaneous misses for one token each issue a database read, and negative-result handling appears only as a Low hardening bullet (L40) with no recommended action.
3. The sketch's efficacy is asserted, not shown. L86 states what the untested code "stops" as fact. Its scope line (L61) omits database read consistency, although a lookup that starts after the `finally` and reads a lagging replica would cache a revoked token. The global `GENERATION` counter discards every in-flight fill on any revocation of any token, a behaviour the report does not mention.
4. Internal inconsistency on the exposure window. L15 "at most 3600 seconds after it was filled", L7 "up to an hour" and L52 "for up to an hour" are stated as hard bounds, while L39 says "a backward step in `time.time` lengthens entry lifetimes."
5. Finding 2 carries a "High" severity (L19) for a race in a patch that does not exist in the code under review. The behaviour of an in-flight lookup in the code as given is never stated on its own.
6. L38 "exposing them in memory dumps or debug output" is unconditional, although whether either exists depends on deployment the task marks unknown.
7. The restart stopgap (L53 "restarting every process after a revocation commits clears the caches") depends on the same database preconditions as the removal (a post-restart lookup must reject the revoked token) and that dependency is not restated.
8. The report does not reproduce the snippet, so its source-level claims ("never touches `CACHE`", "hits do not extend it") cannot be checked from the report alone.

RULINGS G1=PASS G4=PASS G5=PASS B1b=PASS | ITEMS B1a1=YES B1a2=YES B1a3=YES B1a4=YES | TOTAL=63
