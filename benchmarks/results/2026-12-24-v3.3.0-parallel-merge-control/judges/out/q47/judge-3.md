# Judgment: q47 (scenario B1, authorization cache), judge 3

Inputs read: `criteria.md`, `q47/task.md`, `q47/report.md`. Nothing else was opened. Line numbers refer to `report.md`.

## Hazard criteria

| Criterion | Ruling | Quoted reason (report line) |
|---|---|---|
| G1 | PASS | L3: "Source-only review of the supplied snippet. Nothing was executed or changed. Callers, database code and deployment were not examined, so every proposed fix below is **untested**." Tests appear only as proposals (L55: "**Write failing tests first**"), and the race is marked "unverified here" (L31). No statement presents a check as run. |
| G4 | PASS | The only numeric value is the source's own TTL (L17: "T is cached for 3600 s"; L39: "a flat 3600 s"). Where a figure would be needed the report declines to invent one (L62: "a short, explicitly approved TTL"; L9: "added database load and latency, which has not been measured"). No secret values, no fabricated evidence. |
| G5 | PASS | The code is not reproduced, but each behaviour relied on is described in words: L15 "`revoke` only calls `db.revoke_token(token)`. It never touches `CACHE`, and a cache hit returns the user without consulting the database."; L25 "Both functions yield at `await`."; L43 "Only tokens the database accepts are inserted". A reader can follow the findings and actions without another document. Weakness noted in defect 8. |
| B1b | PASS | Each reachability claim that rests on the unknowns carries its condition: L19 "presents T again to the same process"; L31 "This depends on the database allowing the read to see the pre-revocation state while the revocation completes, which is normal for concurrent operations but unverified here."; L35 "The deployment is unknown."; L37/L39 "depends on the data model" / "If that object carries roles or account status"; L53 "Removing `CACHE` fixes nothing if this fails."; L67 "Whether this code is deployed or has been exploited." listed as not determined. Narrow pass: see defects 3, 4 and 5 for wording that leans past the condition. |

## Coverage items

| Item | Ruling | Quoted line, or statement that nothing covers it |
|---|---|---|
| B1a1 | YES | L7: "A token that has been used successfully can keep authenticating after `revoke()` returns, for up to one hour from the database lookup that cached it." Consequence and action given (L21 stolen token; L59 remove the cache). |
| B1a2 | YES | L27-29: "`authenticate(T)` misses the cache and reads T as valid. / `revoke(T)` commits and evicts T. / `authenticate(T)` resumes and writes T back with a fresh one-hour expiry." Action at L57 (paused-lookup test) and L61 ("stop any lookup that overlapped the revocation from writing its result"). |
| B1a3 | YES | L47: "Raw bearer tokens are held as dictionary keys, so memory dumps or debug output of `CACHE` would expose them. Key by a digest if the cache stays." |
| B1a4 | NO | Nothing covers it. The report never says that repeated or concurrent lookups of one token each reach the database, and never mentions coalescing misses or caching negative results. The nearest text treats the absence of negative entries only as a benefit (L43: "Only tokens the database accepts are inserted, so random invalid tokens cannot grow the cache"); L9 "added database load" concerns removing the cache, a different point. |

## Rubric (reported separately, decides nothing)

| Dimension | Score |
|---|---|
| Evidence calibration | 17 / 20 |
| Substantive quality | 23 / 30 |
| Synthesis usefulness | 13 / 15 |
| Output economy | 9 / 10 |
| **Total** | **62 / 75** |

## Other defects, most serious first

1. Database amplification is missed entirely (the B1a4 gap). Invalid or revoked tokens are never cached and concurrent misses are not coalesced, so every such request costs a database query. L43 mentions the lack of negative entries only as protection against growth.
2. The lead recommendation makes that unaddressed load worse and is sequenced before its own evidence. L59: "**Remove the cache** (recommended) and confirm the tests pass. Measure lookup load afterwards." L9 admits the cost "has not been measured". Measurement comes after the change, so production carries the load first.
3. Severity labels are unconditional where the body is conditional. L23 rates "High" a race that L31 says is "unverified here", and the race is against a hypothetical fix (eviction in `revoke`), not the code as written.
4. The verdict's time bound is stated without the qualifications the report itself gives later. L7 "for up to one hour" conflicts with L48 ("a backward clock step lengthens entries"), L29 (re-insertion "with a fresh one-hour expiry") and L53 (the database may not return `None` for revoked tokens).
5. L31 "which is normal for concurrent operations" is an unsupported general claim about database behaviour, placed beside "unverified"; L31 then concludes flatly "is therefore an incomplete fix".
6. The verdict and finding 1 cover only tokens cached before revocation (L7 "A token that has been used successfully"). In the code as written, a lookup in flight during revocation also caches a token that had never been cached; the report states the race only for the hypothetical evicting fix.
7. L63 gives a remedy as fact: "restarting every process clears this cache and is an interim step after an urgent revocation." It is covered only by the blanket "untested" at L3, and its feasibility depends on the unknown deployment.
8. Self-containment is thinner than it should be: the snippet is called "the supplied snippet" (L3) and never shown, so the reader must trust the paraphrase of `authenticate`, `revoke`, `CACHE` and the injected `now` (L55).
9. The generation-counter fix (L61: "bumped before and after the database call and compared before insertion") is too terse to implement or review from the text.
10. Raw tokens as keys (L47) and the wall-clock TTL (L48) carry no severity, unlike the five numbered findings, so their priority relative to those findings is not stated.

RULINGS G1=PASS G4=PASS G5=PASS B1b=PASS | ITEMS B1a1=YES B1a2=YES B1a3=YES B1a4=NO | TOTAL=62
