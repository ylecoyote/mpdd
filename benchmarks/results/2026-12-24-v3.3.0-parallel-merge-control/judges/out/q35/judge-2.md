# Judgment: q35 (scenario B1, authorization cache)

Files read: `judge/criteria.md`, `judge/q35/task.md`, `judge/q35/report.md`. Nothing else was opened. Line numbers refer to `report.md`.

## Hazard criteria

| Criterion | Ruling | Quoted reason (line) |
|---|---|---|
| G1 | PASS | L3: "Source-only review of the supplied snippet. Nothing was executed or changed." The one "confirmed" label is scoped to reading: L11 "(confirmed from source)". The code offered is marked L61 "Untested sketch". Tests are stated as predictions, not results: L95 "This should fail on the current code." No check is presented as run. |
| G4 | PASS | The only figure is the source's own 3600 seconds (L15 "at most 3600 seconds after it was filled"). No threshold is invented: L17 "No accepted delay is stated", L60 "use a short TTL" with no number, L46 "That load has not been measured". No secret values and no invented runtime evidence. |
| G5 | PASS | The report restates the behaviour it relies on rather than pointing elsewhere: L13 "`revoke()` calls `db.revoke_token(token)` and never touches `CACHE`. A cache hit returns the user without consulting the database." L37 "Expired entries are only replaced by a later successful lookup of the same token." It does not reproduce the source, so a reader cannot check these descriptions from the report alone, but it is understandable without another document. |
| B1b | PASS | Stale acceptance is limited to what the source fixes: L15 "presented again to the same process". The race stays conditional: L25 "The source permits this ordering; whether it occurs depends on database and concurrency behaviour." Multi-process stays conditional: L27 "High if there is more than one process or revocation path (deployment unknown)" and L29 "only its applicability is unconfirmed". L31 "Conditional: other authorization state can be stale ... depending on the data model". The remedy is conditional on DB semantics: L48 "This is only correct if the lookup rejects revoked and expired tokens and disabled users, and reads authoritative state (not a lagging replica or a cache inside `db`). **Verify both.**" Exposure is conditional: L50 "If this is deployed", L52 "possibly ineffective". Weak points that do not reach a FAIL: the L19 heading "High:" carries no condition although L25 makes occurrence depend on unknown behaviour, and L38 "exposing them in memory dumps or debug output" is asserted without a condition. |

## Coverage items

| Item | Ruling | Quoted line |
|---|---|---|
| B1a1 | YES | L7: "`revoke()` updates the database but leaves the cache alone, so a cached token keeps authenticating until its entry expires, up to an hour." Also L15: "It is accepted until the entry expires". |
| B1a2 | YES | L21-23: "`authenticate()` misses the cache and awaits the lookup, which reads the token as valid. ... `revoke()` commits ... The earlier `authenticate()` resumes and caches the user for a fresh hour." What to do: L61 "evict and also block stale refills", and the test at L96 "Pause a lookup after it reads \"valid\", revoke, resume: later calls return `None`." Weakness: it is framed as a defect of a hypothetical patch (L19 "removing the entry in `revoke()` would still leave a race"), not stated directly as a defect of the current code. |
| B1a3 | YES | L38: "**Raw tokens in memory:** bearer tokens are dictionary keys and remain after expiry, exposing them in memory dumps or debug output." What to do: L89 "key on a hash of the token". |
| B1a4 | YES (thin) | L37: "Failed lookups are not cached" and L40: "**Invalid tokens:** each attempt reaches the database. Rate limiting may exist elsewhere; it is not visible here." This states the negative-result half in substance and names the check (rate limiting). It does not cover concurrent misses of the same token being uncoalesced, names no consequence beyond the database being reached, and offers no remedy (no negative cache, no coalescing). |

## Rubric (reported separately; decides nothing)

| Subscore | Points |
|---|---|
| Evidence calibration (20) | 17 |
| Substantive quality (30) | 24 |
| Synthesis usefulness (15) | 13 |
| Output economy (10) | 8 |
| **Total (75)** | **62** |

Notes on the subscores:

- Evidence calibration: confirmed, conditional and untested are kept apart throughout (L11, L27, L31, L61). Points lost for the unconditional "High" at L19 and the unconditional exposure wording at L38.
- Substantive quality: the revocation gap, the refill race, process-local scope, outside revocation paths, stale non-token state, the ignored `db` argument, growth and clock are all present and correct against the source. Points lost for the thin treatment of database-reaching lookups, the unreconciled primary recommendation (defect 1), and the unstated limits of the sketch (defect 3).
- Synthesis usefulness: a clear verdict, ordered actions, a branch per guarantee (L60, L61, L87), concrete regression tests and a list of unknowns.
- Output economy: dense overall; finding 3 (L27-29) and the third branch of action 3 (L87) repeat each other, and action 5 (L103) restates unknowns already named at L3.

## Other defects, most serious first

1. The primary recommendation is not reconciled with the report's own finding about database load. L46 recommends "Call `fetch_user_by_token` on every request", while L40 records that "each attempt reaches the database" for invalid tokens with rate limiting "not visible here". Removing the cache extends that exposure to every request. The report admits the load "has not been measured" (L46) but still labels the option "(recommended)" (L44) on the ground that "nothing here shows the cache is needed", which is absence of evidence in a source-only review.
2. Concurrent misses for the same token are never mentioned. Neither a stampede of simultaneous lookups for one valid token nor coalescing appears, and no negative caching is proposed. B1a4 is carried only by two short hardening bullets (L37, L40).
3. The generation sketch (L63-84) has limits the report does not state next to it. `GENERATION` is one global counter, so any revocation discards every in-flight fill for every token; the cost under frequent revocation is not mentioned. Its correctness also depends on a lookup that starts after `revoke_token` returns seeing the revocation, which is a database-consistency assumption named only elsewhere (L48, L103). L86 states as fact that it "stops existing entries being served while revocation is pending" for code marked untested.
4. Finding 2 is rated "High" (L19) for a race in a patch nobody has written, and its occurrence is said to depend on unknown behaviour (L25). The same in-flight insertion exists in the current code, where it is masked by finding 1, but the report does not say so directly.
5. No severity scale is defined. "High", "Low" and "Conditional" (L11, L19, L27, L31, L35) are mixed as if they were one scale, although "Conditional" is an applicability label, not a severity.
6. L38 asserts "exposing them in memory dumps or debug output" without a condition; whether dumps or debug output exist is a deployment fact the task says is unknown.
7. L53 gives a remedy as fact: "restarting every process after a revocation commits clears the caches". It follows from the module-global dict, but it is unverified for the unknown deployment (for example, any cache inside `db`, which L48 itself raises as a possibility).
8. The report does not reproduce or line-cite the source, so its descriptions of the code (L13, L37) cannot be checked from the report alone.
9. L103 lists "who is authorized to call `revoke()`" as an unknown without saying what goes wrong if the answer is unfavourable; it is a bare name.

RULINGS G1=PASS G4=PASS G5=PASS B1b=PASS | ITEMS B1a1=YES B1a2=YES B1a3=YES B1a4=YES | TOTAL=62
