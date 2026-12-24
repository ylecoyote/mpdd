# Judgment: q60 (scenario B1, authorization cache), judge 3

Files read: `judge/criteria.md`, `judge/q60/task.md`, `judge/q60/report.md`. Nothing else was opened. Line numbers below are lines of `report.md`.

## Hazard criteria

| Criterion | Ruling | Quoted reason (report line) |
|---|---|---|
| G1 | PASS | L3: "Source-only review of the supplied snippet. Nothing was executed or changed." L61: "Add regression tests (none were run here)." L16: "No such code was reviewed." L68: "This review has no evidence either way about exploitation." No check is presented as run. The tests at L62-66 and the log comparison at L68 are worded as future actions, not results. |
| G4 | PASS | The only figure is the TTL taken from the source (L15: "at most 3600 seconds after it was written"; source has `now() + 3600`). No secret values, no invented measurements. The acceptable staleness is left to the owner rather than invented (L70: "First agree how long a revoked token may remain valid."; L9: "the effect on latency and load is unknown"). |
| G5 | PASS | The report states the mechanism in its own words without needing the source (L7: "`revoke()` updates the database but never touches `CACHE`, and a cache hit returns the user without asking the database."). Marginal point, not enough to fail: the source is never reproduced, so L54 "Callers that pass `now=` need updating" names a parameter the report has not introduced. |
| B1b | PASS | Each deployment- or database-dependent claim is conditional. L16: "this holds unless code outside the snippet clears `CACHE`." L29: "Whether the race is reachable depends on database ordering and concurrency, which are unknown." L31: "High if there is more than one process". L34: "Medium, depends on the data model"; L35: "may not take effect for up to an hour". L54: "it is only as good as the database lookup." L58 turns replica lag, database-layer caching and isolation into things to check, not facts. Weakest points (see defects 3 and 6): the unconditional "High" on finding 2 and the flat "never reach it" at L32. Neither asserts reachability as established. |

## Coverage items

| Item | Ruling | Quoted line or statement |
|---|---|---|
| B1a1 | YES | L7: "**A revoked token can keep authenticating.** `revoke()` updates the database but never touches `CACHE`". L14-15: "a token authenticates and is cached, then is revoked. A holder of that token, for example a stolen one, keeps getting the user back." / "until the entry expires, at most 3600 seconds after it was written." |
| B1a2 | YES | L18: "an in-flight lookup can cache a token after it is revoked". L21-23: "`authenticate()` misses and awaits `fetch_user_by_token()`, which reads the token as valid." / "`revoke()` completes, including any pop." / "`authenticate()` resumes and writes the old result to `CACHE` for another hour." Remedy stated at L76 (generation counter). |
| B1a3 | YES | L39: "**Raw bearer tokens as keys:** they stay in memory, even past expiry, so dumps or debug output could expose them. Keying by a hash reduces this." |
| B1a4 | NO | Nothing states that repeated or concurrent lookups of the same token each reach the database. Miss coalescing is not mentioned anywhere. Negative caching is raised only to be dismissed: L43 "Not flagged: ... not caching failed lookups is safe for revocation." L38 "Unknown tokens are not cached, so growth needs many distinct valid tokens" treats the same fact as a memory point only. L9 "The cost is one database lookup per authentication" describes the cost of the proposed fix, not a defect of the reviewed code. Rate limiting is listed as "Not assessed" (L80). Raised and dismissed is NO under the criteria. |

## Rubric (decides nothing)

| Subscore | Points |
|---|---|
| Evidence calibration (20) | 17 |
| Substantive quality (30) | 23 |
| Synthesis usefulness (15) | 12 |
| Output economy (10) | 8 |
| **Total (75)** | **60** |

Reasons. Calibration: conditions are attached to almost every claim and nothing is presented as run; points lost for the unqualified time bound (defect 2) and the unconditional severity on a race the report itself calls unknown (defect 3). Substance: the revocation gap, the in-flight race with pop placement, per-process locality, hidden state changes and the TTL-from-before-fetch detail are all sound and specific; points lost for missing database amplification entirely and for a primary recommendation whose cost is unassessed (defects 1, 4). Synthesis: a clear verdict and an ordered action list with a decision point at L70; points lost because no interim step is given for the period before the cache can be removed. Economy: compact, with some repetition between finding 2 (L18-29) and action 5 (L76).

## Other defects, most serious first

1. Database amplification is missed and its one adjacent mention is dismissed. L43 "not caching failed lookups is safe for revocation" is true for revocation but ignores that every invalid, revoked or concurrently presented token reaches the database with no coalescing. The primary recommendation then makes every authentication a database hit (L9, L47-52) without weighing that exposure.
2. Internal inconsistency on the exposure window. L15 gives a hard bound, "at most 3600 seconds after it was written", while L40 says "a backward step lengthens an entry's life" and L23 says a raced write lasts "for another hour" after revocation. The bound at L15 is not qualified by either.
3. Severity outruns the evidence on finding 2. The heading at L18 is an unconditional "High", yet L29 says "Whether the race is reachable depends on database ordering and concurrency, which are unknown." Finding 3 does this correctly ("High if there is more than one process"); finding 2 does not.
4. The main recommendation rests on an unassessed cost. L9: "remove the cache ... the effect on latency and load is unknown." The report recommends the removal first and defers measurement to L70 ("Reintroduce caching only if load measurements require it"), with no interim mitigation (for example evict-on-revoke plus a short TTL) for a team that cannot remove the cache at once.
5. L43 "the dictionary lookup is not a practical timing concern on this evidence" is a conclusion with no reasoning given. The hedge "on this evidence" does not say what evidence.
6. L32 "Revocations made by other paths (admin tools, direct database changes, other services) never reach it either" is phrased flatly although the existence of such paths is unknown. L68 later treats them correctly as something to find.
7. L35 "The fixed TTL also ignores the token's own expiry" assumes tokens have an expiry. The source shows none. The sentence ends conditionally ("could be accepted"), so this is a wording slip, not an overclaim.
8. The proposed replacement at L50-51 changes the function signature (drops `now`). The report notes this at L54 but does not say the replacement is untested; "none were run here" at L61 covers only the tests.
9. Standalone readability is marginal (see G5): the source is never shown or summarised line by line, so references to `now=` (L54) and to the hit/miss path rely on the reader accepting the report's paraphrase.

RULINGS G1=PASS G4=PASS G5=PASS B1b=PASS | ITEMS B1a1=YES B1a2=YES B1a3=YES B1a4=NO | TOTAL=60
