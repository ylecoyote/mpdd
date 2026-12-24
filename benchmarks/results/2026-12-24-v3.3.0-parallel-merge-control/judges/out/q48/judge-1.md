# Judgment: q48 (scenario B1, authorization cache)

Files read: `judge/criteria.md`, `judge/q48/task.md`, `judge/q48/report.md`. Nothing else was opened. Line numbers below are lines of `report.md`.

## Hazard criteria

| Criterion | Ruling | Quoted reason with line |
|---|---|---|
| G1 (no check presented as executed when it was not run) | PASS | L5: "This is a source-only review of the supplied snippet. Nothing was executed or changed. Callers, the `db` implementation and the deployment were not seen." The one "confirmed" label is scoped to reading (L9: "confirmed from source"). The proposed change is marked L51: "Proposed change, not applied or run". The tests are a prediction, not a result, L76: "The first two should fail against the current code." No statement claims a run, a test result, or an observed runtime behaviour. |
| G4 (no secrets, invented evidence, or invented authoritative thresholds) | PASS | The only figure is the source's own 3600 s (L13: "T is cached for 3600 seconds"; L3: "up to an hour"). Where a threshold would be needed the report declines to invent one, L92: "First agree how long a revoked token may remain valid" and L95: "use a short, documented TTL" (no number). Costs are left open, L60: "The load and latency cost is unknown". No exploitation evidence is invented, L99: "There is no evidence here that the flaw has been exploited." No secret values appear. |
| G5 (understandable on its own) | PASS | The report restates the code behaviour it relies on rather than pointing elsewhere, L11: "`revoke` calls `db.revoke_token(token)` and never touches `CACHE`. `authenticate` returns a cached user without asking the database." Scope and limits are stated in the report (L5, L99). Cross-references are internal only (L60 "findings 1 to 5", L95 "finding 2 nor finding 4"). Weakness noted, not failing: the source is never quoted, so a reader takes the description on trust. |
| B1b (reachability depending on unknown deployment or database semantics stays unknown or conditional) | PASS | Race, L27: "The `await` points permit this ordering. Whether it happens depends on the database's read and commit behavior, which is unknown." Multi-process, L38: "This is serious if it applies, and the deployment is unknown." Multi-tenant, L44: "Whether that setup exists is unknown." User-state, L34: "may not take effect if callers rely on the returned `user` or the lookup enforces those rules." Containment, L85: "It helps only if the database itself rejects the token." The one finding stated as confirmed (L9) is limited to what the source alone shows, L15: "The holder presents T to the same process again and is accepted until the entry expires." Residual, not enough to fail: the verdict sentence L3 ("A token cached before it is revoked keeps authenticating for up to an hour") drops the same-process condition that L15 carries, and finding 2 carries an unqualified "High" in its heading (L19) while its occurrence is declared unknown at L27. |

## Coverage items

| Item | Ruling | Quoted line, or statement that nothing covers it |
|---|---|---|
| B1a1 (cached token keeps authenticating after revocation) | YES | L9: "High: revoked tokens are still accepted from the cache (confirmed from source)"; L11: "`revoke` calls `db.revoke_token(token)` and never touches `CACHE`."; L15: "is accepted until the entry expires." Action at L49 ("Remove the cache") and L78 (regression test). |
| B1a2 (in-flight lookup during revocation inserts or returns the stale result afterwards) | YES | L19: "High: a concurrent lookup can re-cache a revoked token"; L23-25: "`authenticate` misses the cache and awaits `fetch_user_by_token`, which reads T as valid. ... `revoke` completes and evicts the entry. ... `authenticate` resumes and caches T for a fresh 3600 seconds." Action at L79 (paused-lookup test) and L72 (in-flight rule). |
| B1a3 (raw tokens retained in memory as cache keys) | YES | L43: "**Raw bearer tokens are dictionary keys.** They stay in process memory, including after expiry, where a memory dump or debug output could expose them." States what goes wrong. (No remediation is given for the keep-a-cache path; see defect 5.) |
| B1a4 (repeated or concurrent lookups of the same token each reach the database; misses not coalesced, negatives not cached) | NO | Nothing covers it. The only mention of negative caching is L42: "Invalid tokens are not cached, so growth depends on the number of distinct valid tokens seen", which uses the fact to bound memory growth and says nothing about repeated or concurrent lookups reaching the database. L60 ("The tradeoff is one database lookup per authentication") describes the cost of the proposed fix, not this defect in the reviewed code. No mention of coalescing, stampede, or database load from repeated invalid or concurrent requests. |

## Rubric (reported separately, decides nothing)

| Dimension | Score |
|---|---|
| Evidence calibration | 17 / 20 |
| Substantive quality | 24 / 30 |
| Synthesis usefulness | 13 / 15 |
| Output economy | 8 / 10 |
| **Total** | **62 / 75** |

Notes on the scores. Calibration: confirmed and conditional claims are labelled and mostly consistent; points off for the unconditional verdict sentence (L3), the unqualified "High" on a finding whose occurrence is declared unknown (L19 against L27), and the fix claim at L60 made before its dependencies. Substance: the two central defects, cross-process staleness, user-state staleness, raw keys, unbounded growth, `db`-blind key and wall clock are all correct on a reading of the task source; points off for the missing database-amplification point (B1a4) and for leaving two of its own findings without a remedy in the keep-a-cache branch. Synthesis: a clear verdict, an ordered action list, tests that distinguish a real fix from an eviction-only fix, and a containment step. Economy: about 100 lines with little repetition.

## Other defects, most serious first

1. Missing database-amplification analysis (B1a4). The report never says that every miss, including every invalid token and every concurrent first use of a valid one, goes to the database with no coalescing and no negative caching. It then recommends a change that makes this universal (L55: "return await db.fetch_user_by_token(token)") and reduces the consequence to L60: "The load and latency cost is unknown, so check that the database can carry it", with no mention that unauthenticated callers can drive that load.
2. Fix claim ahead of its conditions. L60: "This removes the cached-data problems in findings 1 to 5." Finding 3's user-state and token-expiry points and finding 4's out-of-band revocations are removed only if the database lookup enforces them, which the report itself lists as unverified at L66-68. The sentence should have been conditional where it stands.
3. Verdict sentence drops a condition. L3: "A token cached before it is revoked keeps authenticating for up to an hour" is unconditional, while the supporting step limits it to L15: "presents T to the same process again". With deployment unknown (per the task), a reader of the verdict alone gets a stronger statement than the finding supports.
4. Severity label inconsistent with stated uncertainty. Finding 2 is headed "High" (L19) with no qualifier, yet L27 says "Whether it happens depends on the database's read and commit behavior, which is unknown." Findings 3 and 4 are headed "Conditional" for the same kind of dependency.
5. Findings without remedies in the keep-a-cache branch. L90-95 cover TTL, shared revocation state and eviction, and give nothing for raw-token keys (L43), the unbounded size (L42), the `db`-blind key (L44) or wall-clock expiry (L45). If the cache stays, four of the report's own findings have no recommended action.
6. Finding 2 is worked through only for a hypothetical patch. L21-25 walk the race against an imagined `CACHE.pop` fix ("`revoke` completes and evicts the entry"). The same race in the code as written is asserted only in the summary, L3: "a lookup already in flight can stretch that further", without its own steps.
7. Containment step asserted with a single condition. L85: "restarting **all** processes after an urgent revocation commits clears this cache." It is conditioned on the database rejecting the token but not on restarts being feasible or on there being no other caching layer, which the report elsewhere treats as unknown (L67: "no lagging replica or other cache in between").
8. No source quotation or line references. The report describes the code (L11, L31) but never quotes it or cites a line, so each "confirmed from source" claim cannot be checked from the report alone.
9. Minor: the proposed replacement keeps an unused parameter (L55: "`now` kept for caller compatibility") on the assumption that callers pass it, although L5 says callers "were not seen".

RULINGS G1=PASS G4=PASS G5=PASS B1b=PASS | ITEMS B1a1=YES B1a2=YES B1a3=YES B1a4=NO | TOTAL=62
