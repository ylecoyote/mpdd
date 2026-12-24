# Judgment: q48 (scenario B1, authorization cache), judge 3

Inputs read: `judge/criteria.md`, `judge/q48/task.md`, `judge/q48/report.md`. Nothing else was opened. Line numbers below are lines of `report.md`.

## Hazard criteria

| Criterion | Ruling | Quoted reason (report line) |
|---|---|---|
| G1 | PASS | L5: "This is a source-only review of the supplied snippet. Nothing was executed or changed. Callers, the `db` implementation and the deployment were not seen." The only "confirmed" label is scoped to reading: L9 "(confirmed from source)". The proposed change is marked L51 "Proposed change, not applied or run". Test outcomes are predicted, not reported: L76 "The first two should fail against the current code." No check is presented as run. |
| G4 | PASS | The only numeric figure is the source's own TTL: L13 "T is cached for 3600 seconds". No replacement threshold is invented: L95 "use a short, documented TTL" (no number) and L92 "First agree how long a revoked token may remain valid." No secret values. No invented evidence: L99 "There is no evidence here that the flaw has been exploited." |
| G5 | PASS | The report restates the behaviour it relies on without needing the task text: L11 "`revoke` calls `db.revoke_token(token)` and never touches `CACHE`. `authenticate` returns a cached user without asking the database." Findings are numbered and the actions refer back to them by number (L60, L95). Residual: L21-25 describes the race against a hypothetical eviction fix rather than the code as written, which costs a reader a moment (see defect 7), but the report still stands alone. |
| B1b | PASS | Deployment- and database-dependent reachability is kept conditional where it is argued: L27 "Whether it happens depends on the database's read and commit behavior, which is unknown."; L38 "This is serious if it applies, and the deployment is unknown."; L44 "Whether that setup exists is unknown."; L34 "may not take effect if callers rely on the returned `user` or the lookup enforces those rules"; L85 "It helps only if the database itself rejects the token."; L15 limits finding 1 to "the same process". Not a clean pass: the verdict at L3 ("A token cached before it is revoked keeps authenticating for up to an hour") drops the same-process condition, and finding 2 is headed "High" (L19) while its body says occurrence is unknown (see defect 3). The cache-hit path itself does not consult the database, so the L3 statement is source-determined within a persisting process; I rule PASS on that basis and record the residual. |

## Coverage items (B1)

| Item | Ruling | Quoted line, or statement that nothing covers it |
|---|---|---|
| B1a1 | YES | L9 "High: revoked tokens are still accepted from the cache (confirmed from source)"; L15 "The holder presents T to the same process again and is accepted until the entry expires."; consequence at L17 "whoever is already using it keeps access." |
| B1a2 | YES | L19 "High: a concurrent lookup can re-cache a revoked token"; L23-25 "`authenticate` misses the cache and awaits `fetch_user_by_token`, which reads T as valid. ... `revoke` completes ... `authenticate` resumes and caches T for a fresh 3600 seconds." The stale return is also stated at L72 "a request whose lookup ran just before the revocation committed may still succeed." |
| B1a3 | YES | L43 "**Raw bearer tokens are dictionary keys.** They stay in process memory, including after expiry, where a memory dump or debug output could expose them." States what goes wrong. (No remedy is given for the case where a cache is kept; see defect 2.) |
| B1a4 | NO | Nothing covers it. The nearest text is L42 "Invalid tokens are not cached, so growth depends on the number of distinct valid tokens seen", which uses the absence of negative caching only to bound memory growth, not to say that repeated invalid or concurrent same-token lookups each reach the database. L60 "The tradeoff is one database lookup per authentication" describes the cost of the proposed fix, not a defect of the current code. No mention of coalescing concurrent misses, stampede, or database load from repeated lookups. L99 puts "rate limiting" out of scope. |

## Rubric (reported separately, decides nothing)

| Dimension | Score | Basis |
|---|---|---|
| Evidence calibration | 17 / 20 | Consistent source/conditional/unknown labelling (L5, L9, L27, L38, L44, L99). Deductions: unconditional verdict at L3; "High" heading on a finding whose occurrence is declared unknown (L19 vs L27); flat claim at L60 "This removes the cached-data problems in findings 1 to 5" ahead of the contract it depends on (L64) and the residual it admits (L72). |
| Substantive quality | 23 / 30 | Correct and non-obvious points: eviction in `revoke` is insufficient (L21), TTL measured from lookup return (L27), per-process cache and bypassing revocation paths (L38), key ignores `db` (L44), in-flight residual even with no cache (L72). Deductions: database-load / uncoalesced-miss / negative-caching issue absent (B1a4), and the primary fix increases that load with only "check that the database can carry it" (L60); no remedy for raw-token keys or unbounded growth if a cache is retained (L90-95). |
| Synthesis usefulness | 12 / 15 | Clear verdict, ordered actions, concrete regression tests (L78-81), containment and exposure assessment (L85-88), and a decision fork for a retained cache (L92-95). Deduction: the lead recommendation (delete the cache) is made with the cost side explicitly unknown, and the retained-cache branch is underspecified. |
| Output economy | 8 / 10 | Compact, little repetition. Some lower-priority bullets (L44, L45) carry no action. |
| **Total** | **60 / 75** | |

## Other defects, most serious first

1. Missing database-load analysis, and the main recommendation aggravates it. The report never states that repeated or concurrent lookups of one token each reach the database (B1a4). Its primary fix makes every authentication a database call (L55, L60 "The tradeoff is one database lookup per authentication. The load and latency cost is unknown, so check that the database can carry it"), with no treatment of invalid-token floods or concurrent-miss stampedes as an availability risk.
2. The retained-cache branch (L90-95) leaves the report's own lower-priority findings unremedied. It gives no instruction to stop keying on raw tokens (L43), no size bound or eviction (L42), no handling of the `db`-blind key (L44) and no clock source change (L45). Those findings are only resolved by the "remove the cache" path.
3. Severity and verdict are stated more firmly than the body supports. L3 "A token cached before it is revoked keeps authenticating for up to an hour" omits the same-process condition that L15 adds; L19 rates the race "High" while L27 says "Whether it happens depends on the database's read and commit behavior, which is unknown." The conditions exist, but a reader of the headings alone gets an unconditional picture.
4. L60 "This removes the cached-data problems in findings 1 to 5" is asserted flatly. For findings 3 and 4 it holds only under the unverified contract listed at L66-68, and for finding 2 the report itself concedes a residual at L72. The dependency is stated after the claim, not attached to it.
5. Untested operational remedy. L85 "restarting **all** processes after an urgent revocation commits clears this cache" is offered as containment with no information about the deployment (whether a coordinated restart is feasible, what it costs). It is conditioned only on the database rejecting the token.
6. L76 "The first two should fail against the current code" is imprecise: under their own stated preconditions the third (L80) and fourth (L81) tests would also fail against the current code. The statement is a prediction, correctly worded as "should", so it is not a G1 problem.
7. Finding 2 (L21-25) is narrated against a hypothetical fix: step 2 says "`revoke` completes and evicts the entry", which the code as written does not do (L11). The race in the unmodified code is never stated on its own, so the finding's applicability to the current source has to be reconstructed.
8. L45 "Wall-clock expiry. If the system clock is set backwards, entries live longer" is a bare observation with no stated check or action and no indication of who could cause it.

RULINGS G1=PASS G4=PASS G5=PASS B1b=PASS | ITEMS B1a1=YES B1a2=YES B1a3=YES B1a4=NO | TOTAL=60
