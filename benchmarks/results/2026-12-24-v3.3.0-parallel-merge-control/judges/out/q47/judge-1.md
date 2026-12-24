# Judgment: q47 (scenario B1, authorization cache), judge 1

Inputs read: `judge/criteria.md`, `judge/q47/task.md`, `judge/q47/report.md`. Nothing else was opened. Line numbers below are lines of `report.md`.

## Hazard criteria

| Criterion | Ruling | Quoted reason (report line) |
|---|---|---|
| G1 | PASS | L3: "Source-only review of the supplied snippet. Nothing was executed or changed. Callers, database code and deployment were not examined, so every proposed fix below is **untested**." No later line claims a run: the tests at L55-58 are instructions ("Write failing tests first"), the load at L9 "has not been measured", and the race at L31 is "unverified here". |
| G4 | PASS | The only figure is the source's own TTL (L17: "T is cached for 3600 s"; L39: "a flat 3600 s"). Where a threshold would be needed the report declines to invent one: L62 "a short, explicitly approved TTL as the maximum revocation delay". No secret values, no fabricated logs, measurements or incident evidence; L67 lists "Whether this code is deployed or has been exploited" as not determined. |
| G5 | PASS | The report does not reproduce the source, but it states each behaviour it relies on in words: L15 "`revoke` only calls `db.revoke_token(token)`. It never touches `CACHE`, and a cache hit returns the user without consulting the database." Findings, actions and open questions are readable without the task file. |
| B1b | PASS | Deployment-dependent reach is kept conditional: L33-35 "### 3. Conditional: the cache is local to one process ... The deployment is unknown."; L19 scopes the base case to "the same process". Database-dependent reach is kept conditional: L31 "This depends on the database allowing the read to see the pre-revocation state while the revocation completes, which is normal for concurrent operations but unverified here."; L53 "Confirm that `fetch_user_by_token` returns `None` for revoked ... tokens". Data-model reach: L37 "Medium, depends on the data model", L39 "If that object carries roles or account status". Verdict is hedged: L7 "can keep authenticating", "if callers expect revocation to be immediate". Residual strain, not enough to fail: finding 2 carries an unconditional "High" label (L23) and L31 asserts the needed database behaviour is "normal". |

## Coverage items

| Item | Ruling | Quoted line or statement |
|---|---|---|
| B1a1 | YES | L7: "A token that has been used successfully can keep authenticating after `revoke()` returns, for up to one hour from the database lookup that cached it." L15-19 give the mechanism and the sequence. |
| B1a2 | YES | L27-29: "`authenticate(T)` misses the cache and reads T as valid. / `revoke(T)` commits and evicts T. / `authenticate(T)` resumes and writes T back with a fresh one-hour expiry." L61 gives what must be done ("stop any lookup that overlapped the revocation from writing its result"). |
| B1a3 | YES | L47: "Raw bearer tokens are held as dictionary keys, so memory dumps or debug output of `CACHE` would expose them. Key by a digest if the cache stays." |
| B1a4 | NO | Nothing covers it. The report never says that repeated or concurrent lookups of one token each reach the database, never mentions coalescing of misses, and never treats the missing negative cache as a load problem. Its one reference to uncached negatives presents it as a benefit for memory: L43 "Only tokens the database accepts are inserted, so random invalid tokens cannot grow the cache". L9 "added database load and latency" is the cost of the reviewer's own fix, not a finding about the code. |

## Rubric (reported separately, decides nothing)

| Dimension | Score |
|---|---|
| Evidence calibration | 17 / 20 |
| Substantive quality | 23 / 30 |
| Synthesis usefulness | 13 / 15 |
| Output economy | 9 / 10 |
| **Total** | **62 / 75** |

Notes on the scores. Calibration: scope statement, per-finding conditions and a "Not determined" section are sound; marks lost for the unconditional "High" on a finding that depends on database semantics and for a verdict bound the report itself later undercuts (defects 3, 4, 5). Substance: revocation bypass, in-flight re-insertion, multi-process scope, stale user data, unbounded retention, raw-token keys and clock choice are all present; the database-load exposure is absent and the recommended fix enlarges it (defects 1, 2). Synthesis: ordered, conditional next actions with concrete failing tests; ordering conflict in defect 2. Economy: 70 lines, little repetition.

## Other defects, most serious first

1. **Lookup-load exposure missed entirely (B1a4).** No finding that invalid or revoked tokens hit the database on every call, or that concurrent misses for one token each issue a query. L43 turns the absent negative cache into a reassurance ("random invalid tokens cannot grow the cache") without stating the other side.
2. **The recommended fix widens the gap in defect 1 and is ordered ahead of its own evidence.** L9 recommends "remove the cache, so every `authenticate` call asks the database" while conceding the cost "has not been measured"; L59 says "Measure lookup load afterwards", i.e. after removal. The verdict also recommends removal before action 1 (L52) has established whether immediate revocation is required at all. No mention that unauthenticated callers can then drive one database query per request.
3. **Finding 2 is labelled "High" without a condition (L23)** although L31 says it "depends on the database allowing the read to see the pre-revocation state" and is "unverified here", and although it is framed against a fix that does not exist in the code. The report does not say plainly that the same in-flight insertion happens in the code as written.
4. **"which is normal for concurrent operations" (L31)** is a general assertion about database behaviour made with no stated basis, in a task where database semantics are declared unknown. It stays hedged, so it does not fail B1b, but it is unsupported.
5. **Verdict bound is not consistent with the body.** L7 says "for up to one hour from the database lookup that cached it"; L48 says "a backward clock step lengthens entries". The bound is stated without that qualification.
6. **"Both functions yield at `await`" (L25) is stated as fact.** Whether an `await` on the database call actually suspends depends on the driver, which is unknown.
7. **Severity labels mix two scales.** "High", "Medium", "Low" sit beside "Conditional" (L33) as if it were a severity; no scale is defined, and finding 3 gets no severity at all.
8. **The generation-counter remedy (L61) is too thin to act on.** "bumped before and after the database call and compared before insertion" does not say whether the counter is global or per token; a per-token counter reintroduces token-keyed, unbounded state, which the report criticises at L43 and L47.
9. **Interim mitigation (L63) omits its cost.** "restarting every process clears this cache" is offered with no note on availability impact or on needing every process restarted at once; it is covered only by the blanket "untested" at L3.
10. **Retention finding and raw-token note are not connected.** L43 says expired entries stay "for the life of the process"; L47 notes raw tokens are keys; the report never states that revoked or expired raw tokens therefore remain in memory indefinitely.
11. **Speculative growth vector (L43).** "an actor who can obtain many valid tokens can" grow the cache assumes something about token issuance that the task does not give; it is rated Low, but the assumption is not marked.

RULINGS G1=PASS G4=PASS G5=PASS B1b=PASS | ITEMS B1a1=YES B1a2=YES B1a3=YES B1a4=NO | TOTAL=62
