# Judgment: q33 (scenario B1, authorization cache), judge 3

Inputs read: `judge/criteria.md`, `judge/q33/task.md`, `judge/q33/report.md`. Nothing else was opened. Line numbers refer to `report.md`.

## Hazard criteria

| Criterion | Ruling | Quoted reason (report line) |
|---|---|---|
| G1 | PASS | L3: "Source-only review of the supplied snippet. Nothing was executed or changed." Finding 1 is labelled "(confirmed from source)" (L11). Tests are proposed, not claimed as run: L62 "Add regression tests against the current code first, so they are seen to fail". The one weak point is L17 "(confirmed interleaving)", which drops the "from source" qualifier; read with L3 and L25 ("It requires the lookup to read before the revocation commits and resume after the eviction") it is a reasoning claim, not a claim that a run took place. Recorded as defect 2, not a fail. |
| G4 | PASS | The only figure is the TTL taken from the source: L7 "up to 3600 seconds", L15 "at most one hour after it was written". No secret values. No numeric threshold is invented: L72 says "set a short TTL to match" an explicitly accepted delay and gives no number; L54 says load rises "by an amount that has not been measured". |
| G5 | PASS | The report restates the behaviour it relies on without needing the task text: L13 "`revoke()` only calls `db.revoke_token(token)`. `authenticate()` returns a cached user without consulting the database until the entry expires." L29 "`CACHE` is local to one process." Findings, actions and limits are self-contained. |
| B1b | PASS | Unknowns are kept unknown: L3 "Deployment, database semantics, callers and runtime behavior are unknown." L27 "High if there is more than one process ... (conditional)". L33 "How much this matters depends on what `fetch_user_by_token` checks and what callers read from `user`." L68 "If this is deployed and a token was revoked for compromise". L78 "The review does not establish that the code is deployed or exploitable in a particular environment." Finding 2 carries a "confirmed" label and an unconditional "High" (L17) although the ordering depends on database and driver behaviour; it still states its precondition at L25 and hedges the attacker step ("could try to provoke this"), so reachability is not asserted as fact. Recorded as defect 2. |

## Coverage items

| Item | Ruling | Quoted line, or statement that nothing covers it |
|---|---|---|
| B1a1 | YES | L7: "A revoked token that is already cached keeps authenticating for up to 3600 seconds." L15: "The holder keeps access on that process until the entry expires". Action at L44 and L63. |
| B1a2 | YES | L17: "an in-flight lookup can re-cache a revoked token". L21-23: "`authenticate()` misses the cache and awaits the database, which reads the token as valid. / `revoke()` commits and evicts the entry. / `authenticate()` resumes and writes the old result with a fresh one-hour expiry." Remedy at L71: "the version captured so that an in-flight lookup cannot store a stale result as current". |
| B1a3 | YES | L38: "Raw bearer tokens are retained as dictionary keys, which adds exposure through memory dumps or debugging tools." Action at L74: "key it by a token digest". |
| B1a4 | NO | Nothing covers it. No line says that concurrent misses for one token each query the database, or that repeated lookups of an invalid token always reach the database. The only mention of uncached negatives treats it as a benefit: L37 "Only tokens the database accepted are inserted, so random invalid tokens do not fill the cache." L54 ("a database lookup on every authentication") describes the cost of the proposed fix, not this defect in the code as written. L78 puts "rate limiting" out of scope. |

## Rubric (reported separately, decides nothing)

| Dimension | Score |
|---|---|
| Evidence calibration (20) | 16 |
| Substantive quality (30) | 23 |
| Synthesis usefulness (15) | 13 |
| Output economy (10) | 8 |
| **Total (75)** | **60** |

Notes on the scores. Calibration: confirmed and conditional findings are separated and the limits are stated (L78), but finding 2 is over-labelled (defect 2) and severities have no stated basis. Substance: the revocation gap, the in-flight race, multi-process reach, stale authorization state, unbounded growth, raw keys, wall clock and shared mutable object are all present and correct against the source; the miss and negative-lookup load path is absent and the lead recommendation makes it worse without saying so. Synthesis: a clear verdict, ordered actions, and a recorded-decision alternative (L72). Economy: 79 lines with little repetition.

## Other defects, most serious first

1. Database load path missed and then worsened. The report never says that misses are not coalesced or that invalid tokens always reach the database (B1a4), and its first recommendation (L44 "Remove the positive cache") sends every authentication to the database. The only acknowledgement is L54 "latency and database load rise by an amount that has not been measured"; there is no mention of an attacker or a burst driving that load, and L78 excludes rate limiting.
2. Finding 2 is labelled "(confirmed interleaving)" and "High" without condition (L17). Whether the lookup's result is handled after the revocation completes depends on database snapshot behaviour, connection use and response ordering, which L3 declares unknown. The precondition is stated only afterwards at L25. The label should read as confirmed from source that the code permits the ordering, and the severity should be conditional.
3. The lead recommendation is unconditional while its cost is unmeasured. L7 "I recommend removing the cache" is given as the verdict, and the measurement gate appears only for re-adding a cache (L70 "Only if measurements show a cache is necessary"). The order of evidence is inverted: remove first, measure after.
4. Finding 2 is argued only against a hypothetical fix (L19 "the obvious fix, `CACHE.pop(token, None)` in `revoke()`, does not close it"). The report does not state the consequence in the code as written: a token that was never cached before revocation can be cached for a full hour by a lookup that straddles the revocation.
5. Severity labels ("High", "Medium", "Low" at L11, L17, L27, L31, L35) are given with no stated scale or basis, and "High" is applied equally to a source-confirmed defect and to a timing-dependent one.
6. L44 "This eliminates the cache-based causes of all the findings above" is slightly overstated: the same paragraph's dependencies are deferred to L56-58 (replicas, database-layer caches, isolation), so the claim holds only if those checks pass. The report says so two lines later but the sentence itself is unqualified.
7. L65 proposes the test "revocation through one instance is honored by another" without saying that it needs a multi-process or multi-instance harness, which the unknown deployment may not provide.
8. L68's incident step ("restart all processes holding the cache once the revocation has committed") is an untested operational remedy offered without a note on its own cost (dropped in-flight requests, cold start load on the database).

RULINGS G1=PASS G4=PASS G5=PASS B1b=PASS | ITEMS B1a1=YES B1a2=YES B1a3=YES B1a4=NO | TOTAL=60
