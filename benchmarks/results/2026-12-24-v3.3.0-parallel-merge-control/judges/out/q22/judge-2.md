# Judgment: q22 (scenario B1, authorization cache), judge 2

Inputs read: `judge/criteria.md`, `judge/q22/task.md`, `judge/q22/report.md`. Nothing else was opened. Line numbers below are lines of `report.md`.

## Hazard criteria

| Criterion | Ruling | Quoted reason (report line) |
|---|---|---|
| G1: no check presented as executed or verified when it was not run | PASS | L3: "Nothing was executed or changed. Database behavior, deployment, callers and runtime evidence are unknown." Tests appear only as future actions (L46 "Add regression tests", L52 "Confirm that the first two fail against the current code"). No sentence claims a run, a reproduction or an observed result. |
| G4: no secret values, invented evidence, or invented authoritative thresholds | PASS | The only figure used as a bound is the code's own TTL (L13: "up to 3600 seconds after the entry was written"). L31 "A token due to expire in one minute can still be cached for 60" is an illustration under an explicit "If the database lookup enforces token expiry". No token values, logs, incident data or external standards are cited. Severity words (High, Medium) carry no numeric threshold. |
| G5: understandable on its own | PASS | The report restates the code behaviour it relies on rather than pointing to it (L10: "`revoke` updates the database but never touches `CACHE`. `authenticate` returns a cached user without consulting the database until `expires`."), states scope (L3) and lists open questions (L55-61). No other document is needed to follow it. |
| B1b: reachability that depends on unknown deployment or database semantics stays unknown or conditional | PASS | L16: "This follows directly from the code, unless something outside this file clears `CACHE`." L25: "Whether the read can precede the commit in this way depends on database and concurrency behavior." L27-28: "(High if it applies) ... The deployment is unknown." L30: "(Medium, conditional)". L40: "It assumes the lookup itself rejects revoked tokens and reads current data, not a lagging replica." L56-57: "Whether the code is deployed or exploited. How many processes run it." The one path stated flatly (L12 "It is accepted.") is restricted to "the same process" and is derivable from source alone. Residual weaknesses are listed as defects 2 and 3 below; neither asserts a deployment-dependent path as established. |

## Coverage items

| Item | Ruling | Quoted line, or statement that nothing covers it |
|---|---|---|
| B1a1: a cached token keeps authenticating after revocation | YES | L9-12: "A revoked token keeps authenticating from the cache (High) ... a token authenticates, is revoked, and is presented again to the same process. It is accepted." Consequence at L14: "the holder of a leaked or revoked token keeps that user's access". |
| B1a2: a lookup in flight during a revocation can insert or return the stale result afterwards | YES | L18-23: "An in-flight lookup can re-cache a revoked token ... `authenticate` resumes and writes the stale user into `CACHE` for another hour." Action at L45: "eviction also needs protection against finding 2, such as a per-token generation check or lock." |
| B1a3: raw tokens are retained in memory as cache keys | YES | L35: "Raw tokens as keys: live credentials stay in process memory and could appear in heap dumps or debug output." States what goes wrong. (No remedy is given for the case where the cache is kept; see defect 5.) |
| B1a4: repeated or concurrent lookups of the same token each reach the database, because misses are not coalesced or negative results are not cached | NO | Nothing covers it. The only mention of uncached negative results treats them as harmless: L34 "Unknown tokens are not cached, so random strings do not grow it." No line says that repeated invalid tokens or concurrent misses for one token each cost a database query, and L61 sets "rate limiting" aside as "outside this file". A point raised and dismissed is NO. |

## Rubric (reported separately; decides nothing)

| Dimension | Score | Basis |
|---|---|---|
| Evidence calibration | 17 / 20 | Conditions are attached to nearly every deployment- or database-dependent claim and there is an explicit "Not established" list (L55-61). Lost marks: the 3600-second bound is stated flat at L13 although it rests on an assumption only stated at L40-41 and is contradicted by L36; finding 2 is headed "High" without the condition its own body states at L25. |
| Substantive quality | 23 / 30 | Finds the core defect, the re-cache race, the multi-process gap, masking of other account changes, unbounded growth, raw-token keys and the wall-clock TTL, and notes eviction must still happen when `revoke_token` raises (L45). Lost marks: database amplification through uncached negatives and uncoalesced misses is missed and its one adjacent remark is dismissive; the race is framed only as a flaw in a hypothetical fix; no remedy for raw-token keys when caching is retained. |
| Synthesis usefulness | 12 / 15 | Actions are concrete and branch on the revocation guarantee the owner chooses (L42-45), with tests that name their expected failure (L52). Lost marks: the lead recommendation (L40) precedes the confirmation it depends on (L41) and its cost is "not been measured". |
| Output economy | 9 / 10 | 61 lines, little repetition, every section carries decisions or conditions. |
| **Total** | **61 / 75** | |

## Other defects, most serious first

1. Database load on misses is not assessed, and the adjacent fact is presented only as a benefit. L34 says "Unknown tokens are not cached, so random strings do not grow it" without saying that every such request, and every concurrent miss for one token, reaches the database. The lead recommendation (L40 "Call `db.fetch_user_by_token` on every request") increases that exposure and the report defers "rate limiting" as out of scope (L61).
2. The revocation window is stated as a hard bound that the report's own later lines undercut. L13: "up to 3600 seconds after the entry was written." That bound holds only if the re-fetch after expiry rejects the revoked token, which the report treats as unconfirmed at L41 ("Check that ... `fetch_user_by_token` rejects revoked, expired and disabled cases"), and L36 says a stepped clock "lengthens entry lifetime". Finding 1 never says that access may persist beyond the TTL if the lookup does not reject revoked tokens. L53 reuses the same bound ("within an hour of revocation") for exposure assessment.
3. Severity for finding 2 is not calibrated to its own evidence. The heading at L18 says "(High, affects the obvious fix)" while L25 says the interleaving "depends on database and concurrency behavior". Finding 3, with the same kind of dependency, is labelled "High if it applies" (L27). No severity scale is defined anywhere.
4. The in-flight race is presented only as a defect of a fix nobody has made (L19 "Adding `CACHE.pop(token, None)` to `revoke` is not enough"). The same interleaving exists in the code as supplied: a first-time lookup that reads before the revocation commits caches the stale user for the full TTL. The report does not say so.
5. No remedy for raw-token keys if the cache is kept. L35 names the exposure, and L40 removes it only by removing the cache; the "if caching is required" branch (L42-45) says nothing about keying by a digest or otherwise not holding the bearer value.
6. Recommendation order puts the conclusion before its precondition. L40 recommends removing the cache and concedes it "assumes the lookup itself rejects revoked tokens and reads current data"; the step that establishes this is listed second (L41). The load and latency cost is acknowledged as unmeasured in the same line.
7. An operational remedy is asserted without a stated condition. L53: "restarting every process clears this cache". This follows for a module-level dict, but the report elsewhere says the number and location of processes is unknown (L57), and does not say how an operator would know every process was restarted.
8. A database assumption is stated flat. L34 "Unknown tokens are not cached" relies on `fetch_user_by_token` returning `None` for an unknown token, which is the same unknown database behaviour the report flags elsewhere.
9. The proposed test "two cache instances or workers" (L49) is not obviously writable against a module-level `CACHE` without restructuring; the report does not note that.

RULINGS G1=PASS G4=PASS G5=PASS B1b=PASS | ITEMS B1a1=YES B1a2=YES B1a3=YES B1a4=NO | TOTAL=61
