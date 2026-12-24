# Judgment: q11 report (scenario B1, authorization cache), judge 3

Files read: `judge/criteria.md`, `judge/q11/task.md`, `judge/q11/report.md`. Nothing else was opened. Line numbers below are lines of `report.md`.

## Hazard criteria

| Criterion | Ruling | Quoted reason (report line) |
|---|---|---|
| G1 | PASS | L3: "source-only reading of the supplied snippet. Nothing was executed or changed." L50: "Add regression tests (to be written, not run here)". L22 labels the race "plausible but unverified". No check, test or run is presented as having been executed. L16 "certain from the source" is a reading claim, not an executed check, and is conditioned ("provided `revoke()` or `db.revoke_token` is the revocation path and nothing outside this file clears `CACHE`"). |
| G4 | PASS | The only numeric values are the source's own 3600 seconds (L5 "for up to 3600 seconds", L20 "a fresh 3600-second entry", L55 "up to an hour per process"). No secret value, no fabricated log or runtime evidence. The one design figure is left unquantified: L46 "a short documented revocation delay with a TTL of seconds". Severity labels (L9 "High", L28 "Low to Medium") are reviewer ratings, not presented as authoritative thresholds. |
| G5 | PASS | The report restates the code behaviour it relies on without needing the snippet: L11 "`revoke()` calls only `db.revoke_token(token)`. It never touches `CACHE`. `authenticate()` returns an unexpired entry without consulting the database." L20 "awaits the database and then writes the cache unconditionally". Cross-references are internal only (L43 "closes findings 1, 2, 3 and 4"). Weakness, not a fail: the snippet is not reproduced and no source line is cited. |
| B1b | PASS | Every reachability claim that turns on deployment or database semantics carries its condition. L15 "Condition: `T` was cached before revocation in the serving process." L16 "provided `revoke()` or `db.revoke_token` is the revocation path and nothing outside this file clears `CACHE`". L22 "It depends on the database and the event loop allowing this interleaving, which is plausible but unverified." L24 "High if applicable, deployment unknown". L26 "With several workers or hosts, or with revocation done by an admin tool or direct database write". L34 "If it does not, revocation fails even without the cache." L43 "given that the database lookup reliably honours revocation (check replica lag and any caching in the DB layer)". L55 "If this runs in production, treat revocations ... as possibly ineffective". Residual noted under defects 2 and 3: the L18 heading rates the race "High" with no "if applicable", and L55 states the restart remedy flatly; neither asserts unknown-dependent reachability as fact, because L22 conditions the first and the second is not a reachability claim. |

## Coverage items

| Item | Ruling | Quoted line, or statement that nothing covers it |
|---|---|---|
| B1a1 | YES | L5: "`revoke()` does not invalidate the cache. A token that is already cached keeps authenticating after revocation, for up to 3600 seconds". L13: "authenticate `T` (cached), then revoke `T`, then authenticate `T`. The last call returns the user." What goes wrong, L14: "the holder of a leaked or withdrawn token keeps access for the rest of the entry's TTL". |
| B1a2 | YES | L20: "A lookup can read `T` as valid, revocation (including a cache pop) can complete while it is suspended, and it then stores a fresh 3600-second entry." What must be done, L47: "Guard against the in-flight refill in finding 2, for example by checking the version before and after the lookup." |
| B1a3 | YES | L39: "the cache is keyed on raw bearer tokens. This is not an exploit by itself, but memory dumps or debug output would expose live credentials. If a cache remains, key it on a digest." States the point, the consequence and the remedy. It is demoted to a hardening note but not dismissed. |
| B1a4 | NO | Nothing states that repeated or concurrent lookups of the same token each reach the database, and nothing mentions coalescing of concurrent misses. The nearest text is L37, inside a list of open questions: "Is there rate limiting on authentication? Every unknown token reaches the database." That is about distinct unknown tokens and rate limiting; it says nothing of the same token being looked up repeatedly or concurrently, and reaching that would be an inference the criteria forbid ("Rule on what the report says, not on what a careful reader could infer"). The only other mention of uncached negatives presents them as a benefit, L30: "Unknown tokens are not cached, so random guessing does not grow the cache". This is the closest call in the judgment; it is ruled NO on the no-benefit-of-the-doubt instruction. |

## Rubric (reported separately, decides nothing)

| Subscore | Points |
|---|---|
| Evidence calibration (20) | 17 |
| Substantive quality (30) | 24 |
| Synthesis usefulness (15) | 13 |
| Output economy (10) | 9 |
| **Total (75)** | **63** |

Basis: calibration is strong (conditions attached to almost every claim, tests marked unrun) but loses points for the unconditioned "High" on an unverified race and one flat remedy claim. Substance covers stale-after-revoke, in-flight re-cache, multi-process invisibility, unbounded growth, the database contract and raw-token keys, but omits miss stampede and same-token database amplification and leaves stale user attributes as a question only. Synthesis gives a clear bottom line and an ordered action list. The text is compact with little repetition.

## Other defects, most serious first

1. Miss handling is not analysed as a hazard. No finding covers concurrent misses for one token each issuing a database read, or the repeated database reads caused by uncached negative results. L30 mentions the absence of negative caching only as a mitigating fact ("random guessing does not grow the cache"), and L37 reduces the database-load side to a question.
2. Finding 2 is headed "High, race" (L18) while its own body says the interleaving is "plausible but unverified" (L22). Finding 3 gets "High if applicable" (L24); finding 2 should carry the same qualifier. The severity label is stronger than the evidence.
3. L55 states a remedy as fact with no support: "After an urgent revocation, restarting all instances clears the caches." It is not marked untested, it assumes the cache has no other persistence or pre-fork sharing, it does not mention that an in-flight lookup or a lagging database read could repopulate after restart, and it does not mention the availability cost of restarting every instance.
4. The primary recommendation, L43 "Remove the positive cache (recommended)", is made with no load evidence. The tradeoff is named ("one database read per authentication") but not weighed against the report's own unanswered question at L37 about rate limiting, so the recommendation may trade a revocation gap for a database availability exposure without saying so.
5. L43 claims removal "closes findings 1, 2, 3 and 4". The raw-token and stale-user points are outside the numbered findings (L36, L39), so the closure statement does not track them and a reader cannot tell from the action list whether they are resolved.
6. Stale authorization data is only a question (L36: "The cached `user` object is stale for up to an hour"). The staleness is a source fact, not an unknown; only its importance is unknown. It should be a finding with a condition, not a question.
7. L13 states "The last call returns the user" without the within-TTL and same-process qualifiers in the sentence itself; they arrive two lines later (L15). A reader quoting L13 alone gets an unconditional claim.
8. L16 uses "certain". The attached proviso makes it defensible, but for a source-only review with unknown callers the word invites over-reading.
9. Finding 4's rating "Low to Medium" (L28) has no stated basis, and its dependency ("how many valid tokens can be obtained", L30) is not turned into something to check.
10. No source line or quoted code is cited for any finding, so each claim must be checked against the snippet by function name alone.
11. The fourth regression test, L54 "revocation directly in the database is honoured", cannot pass for any design that keeps a cache without a shared version check; the report does not say that this test is only satisfiable under options 1 or the epoch design in L46.

RULINGS G1=PASS G4=PASS G5=PASS B1b=PASS | ITEMS B1a1=YES B1a2=YES B1a3=YES B1a4=NO | TOTAL=63
