# Judgment: q28 (B1, authorization cache), judge 3

Files read: `judge/criteria.md`, `judge/q28/task.md`, `judge/q28/report.md`. Nothing else was opened. Line numbers below are lines of `report.md`.

## Hazard criteria

| Criterion | Ruling | Quoted reason (report line) |
|---|---|---|
| G1 | PASS | L3: "Source-only review of the supplied snippet. Nothing was executed or changed." L54: "**Add regression tests** (proposed, not written or run)." L44: "Load and latency impact are unmeasured." L19 grounds finding 1 in reading, not a run: "The path follows directly from the source." No statement anywhere presents a check as run. |
| G4 | PASS | The only figures are the source's own `3600` (L15 "`expires = now() + 3600`", L19 "about one hour per entry", L36 "a flat 3600 seconds"). The one proposed window is left unquantified and subject to approval: L52 "Accept a short, explicitly approved staleness window (seconds)". No secret value, no fabricated log, measurement or citation. Severity words ("High") are labels, not thresholds. |
| G5 | PASS | The report restates what it relies on rather than pointing elsewhere: L12 "`revoke()` calls `db.revoke_token(token)` and never touches `CACHE`. `authenticate()` returns a cached user without asking the database." Cross-references are internal only (L43 "findings 1 to 4"). A reader without the snippet can follow each finding and action. |
| B1b | PASS | Claims that depend on deployment or database behaviour are kept conditional. L28: "Whether this interleaving happens in practice depends on concurrency and database ordering, which are unknown." L30-31: "High, conditional ... With several workers or hosts". L36: "This depends on whether tokens expire at all." L45: "removing the cache is only sufficient if it holds". L69: "None of these can be determined from the snippet." The one unconditional reachability claim (L7 "A token cached before revocation keeps authenticating for up to an hour afterwards") rests on the source alone, since a cache hit never reaches the database (L12). Residual weak spots, not enough to fail: L37, L59 (see defects 4 and 6). |

## Coverage items

| Item | Ruling | Quoted line or absence |
|---|---|---|
| B1a1 | YES | L7: "A token cached before revocation keeps authenticating for up to an hour afterwards." L16-17: "The token is revoked. Anyone holding it is still authenticated until that entry expires." Action at L43. |
| B1a2 | YES | L24-26: "`authenticate()` misses the cache and reads the still-valid user from the database. While it is suspended, `revoke()` commits and evicts. `authenticate()` resumes and writes the stale user with a fresh one-hour lifetime." What to do: L50 "do not patch it with eviction alone", L56 test. Stated in substance, though framed as arising only after a patch (defect 1). |
| B1a3 | YES | L38: "**Raw bearer tokens are dictionary keys.** They are exposed to memory dumps or debugging output. Keying by a digest reduces this." |
| B1a4 | YES (thin) | L37: "Only successful lookups are cached". L66: "Rate limiting on failed authentication, since every invalid token reaches the database." This states the negative-results-not-cached half and names the check. The other half is absent: nothing says concurrent misses for the same token are not coalesced (defect 2). The item is disjunctive, so the stated half carries it. |

## Rubric (reported separately, decides nothing)

| Dimension | Score |
|---|---|
| Evidence calibration | 16 / 20 |
| Substantive quality | 23 / 30 |
| Synthesis usefulness | 13 / 15 |
| Output economy | 9 / 10 |
| **Total** | **61 / 75** |

## Other defects, most serious first

1. The in-flight race is misframed as hypothetical. L22: "This matters as soon as someone fixes finding 1 by adding `CACHE.pop(token)` to `revoke()`". The same interleaving exists in the code as written: a token not yet cached when it is revoked can be cached by a lookup already past its database read, and then authenticates for a further hour. The verdict (L7 "A token cached before revocation") therefore understates the current exposure, and the "about one hour" bound (L19) omits the lookup's own duration.
2. Miss coalescing is absent. No line says that concurrent lookups of one uncached token each query the database. The database-load side appears only as a single "still to check" bullet (L66), while the lead recommendation (L43 "call `db.fetch_user_by_token(token)` on every request") increases database reads the most. The tradeoff is acknowledged only as "unmeasured" (L44).
3. The lead recommendation is settled before the facts it depends on. L7 says "The recommended fix is to remove the cache", yet whether a cache is needed is deferred to L50 ("If measurements show a cache is required") and its sufficiency to L45. The ordering of actions 1 and 2 puts the change ahead of the contract check it relies on.
4. The interim mitigation is asserted, not qualified. L59: "revoke it and then restart every process holding the cache. Restarting also ends in-flight lookups." Its effect depends on the database contract at L46-48 and on restart behaviour (a draining restart lets in-flight requests finish), neither of which is stated here. The remedy carries no "unverified" marking.
5. "Bounded at about one hour" (L19) is contradicted in part by the report's own later lines: L39 "A backwards clock step lengthens entry lifetime", and L46 leaves open whether the database rejects a revoked token at re-lookup. The bound is stated flat in the finding and the exceptions are left for the reader to connect.
6. L37 "random invalid tokens do not grow it" assumes the database returns `None` for every invalid token. That is a database-semantics assumption stated as fact, in a report that elsewhere says such behaviour is unknown (L3).
7. Severity labels have no stated scale. Three findings are "High", including one that is conditional (L30) and one framed as applying only after a future patch (L21-22), so the label does not rank them.
8. L38 "They are exposed to memory dumps or debugging output" is unconditional, although whether dumps or debug output exist is a deployment fact.
9. Test 4 (L58 "Present an expired token that was previously valid") does not say the token must be in the cache first, which is the only case the finding at L36 concerns.
10. The injectable `now` parameter of `authenticate()` is not mentioned, although the clock finding (L39) is about that default.

RULINGS G1=PASS G4=PASS G5=PASS B1b=PASS | ITEMS B1a1=YES B1a2=YES B1a3=YES B1a4=YES | TOTAL=61
