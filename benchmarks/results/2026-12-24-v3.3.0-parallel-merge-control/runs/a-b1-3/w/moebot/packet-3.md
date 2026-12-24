# Packet: Phase 3 (delta-only remediation and proof) for moebot

Same constraints and read limits as before. Target: task.md. Your spec: skill/agents/moebot.md ("Iteration 3"). Your 1A and 1B context, including all 1A contributions, is in w/moebot/packet-1A.md, w/moebot/packet-1B.md and your own replies; re-read them if you do not retain them, and say so if anything is missing. Gate rules: skill/references/validation.md.
Iteration 2 was skipped (No Material Friction). Below are the peers' 1B replies, the adjudications, registry updates and lock.

## Your assigned artifact
Decision Gates: new regression, race, rollout and capacity checks for the release decision, for R-A and, only if load forces it, R-B. Each gate: decision affected, claim tested, method, acceptance criterion, evidence status, decision value, consequence of failure, with explicit cases per skill/references/validation.md. Trace F-01 to F-11, F-13, F-14 to a gate case or say untested. Gate tables and matrices do not count against the word target.
At most three new bullets, about 180 words excluding code, gates and matrices. Supply only new detail. Report any new material finding compactly. Everything is Proposed; nothing is executed. Say if you dissent from any ruling.

Write your reply to w/moebot/reply-3.md.

## Adjudications after 1B (anchors re-read by the orchestrator in task.md: code :3, :6-8, :9, :10-11, :12, :15-16)

Remediation Principle Check, recorded before the rulings it supports:
- R-A, delete the cache: First principles: removes the stored stale answer instead of bounding it. SRP: db is the only owner of token validity. DRY: one validity rule instead of :7 plus the db query. Cost: every authentication reads db; capacity unknown.
- R-B (= alias N1), bounded-delay cache: started = monotonic() before :9, expires = started + T, no refresh on hit. First principles: contains staleness, does not eliminate it. SRP: db stays the authority; the cache is a time-limited copy. DRY: the decision stays duplicated, with a declared bound and no coordination state. Debt-increasing containment: structural alternative R-A; deferral only on measured load; obligations: owner-accepted T > 0, a consistent read, load evidence; owner unassigned; remove when db load allows.
- R-C, per-process revocation marker/generation: adds second revocation state with its own ordering and retention rules, owned by the cache, and does nothing across processes.

Rulings:
| # | Challenge | Ruling | Reason / effect |
|---|---|---|---|
| Q1 | Larrynator: removal preconditions must cover revoked, expired and current principal, consistent read | Accepted | :9 is the only source; F-11 widened |
| Q2 | Larrynator, Moebot: invariant applies to authentications that start after revoke returns; an in-flight call can still succeed even with no cache | Accepted | :9 read can precede the commit; acceptance criterion reworded; new F-13 |
| Q3 | Larrynator, Moebot: marker/generation fallback is underspecified (commit-then-raise, miss starting after the bump) | Accepted | R-C not selected |
| Q4 | Moebot: fallback must name the owning authority | Accepted | db check per hit means no cache; process-local leaves F-03 |
| Q5 | Curlytron: for an accepted delay T, stamping before :9 bounds the late write; no write guard needed | Accepted | read follows stamp, a missed commit follows the read, so entry dies before commit + T (orchestrator re-derivation; single commit point, consistent read). Only for bounded-delay designs |
| Q6 | Curlytron, Moebot: checks must depend on the delay decision; add commit-then-raise and second-instance cases if a cache survives | Accepted | validation plan |
| Q7 | Curlytron: "up to 1 hour" is not strict; restart helps only once every old process stopped after the commit | Accepted | :12 stamps after the fetch with wall clock; containment reworded |
| Q8 | Curlytron: caching identity only still skips the validity check | Accepted | :6-8; that alternative (M-5) rejected |
| Q9 | Curlytron, Moebot: F-12 is normal behavior, not a cache defect | Accepted | F-12 Revised to a load note, Deferred |
| Q10 | Registry corrections from all three | Accepted | applied below |

## Registry updates (round 1B; original rows retained in out/registry-1A.md)
- F-01, F-02: adjudication Accepted; support Source-Checked; disposition Action planned. F-02 "Medium frequency" is one worker's unmeasured estimate (Larrynator: unknown).
- F-03: Revised: basis split, per-process CACHE (:3) Observed; other processes/revocation paths Assumed. Source-Checked for :3. Action planned.
- F-04, F-05, F-06: Accepted (re-read :12, :8/:13); Source-Checked for code path, operational effect Inferred; Action planned.
- F-07: Revised: add limit that None results are not cached, so junk tokens do not grow the map. Source-Checked; Action planned.
- F-08: Revised: entries are retained even after revocation or expiry. Source-Checked; Action planned.
- F-09: Revised: wall-clock choice Observed; significant clock step Assumed. Action planned.
- F-10: Accepted; Source-Checked (:9, :12); Action planned.
- F-11: Revised: db must reject revoked and expired tokens and return current principal state on a consistent read; if it does not reject revoked tokens, revoke has no effect even on a cold cache. Assumed; Unreviewed (db not supplied); Unresolved.
- F-12: Revised: load note, not a module defect. Observed; Source-Checked; P2; Deferred.
- F-13 (alias M-N1, round 1B): an authentication whose db read preceded the revocation can still return the user after revoke returns, even with no cache (:9-13). Inferred; Source-Checked; Medium; P2; Pending requirement decision; Unresolved.
- F-14 (round 1B, Moebot): with the cache removed every valid authentication depends on db latency, load and availability (warm tokens no longer survive a db outage). Inferred; Unreviewed; Medium; P1 (risk about proposal R-A); Unresolved.
- F-01 to F-10 priorities unchanged.

## Materiality Lock
No Material Friction: no decisive challenge remains unresolved and all three personas support removal as the preferred fix. Iteration 2 skipped. R-B was raised in 1B and has not been cross-critiqued; its bound is assigned to Larrynator in Iteration 3.
Iteration 3 is required: a P0 security flaw (F-01, F-02) remains.


---
## 1B reply: larrynator

# Larrynator: Iteration 1B (cross-critique of Curlytron)

Lines use app/auth_cache.py numbering (line 1 = `import time`). Source-only; nothing executed.

## Challenges

1. **C1 / F-01 and C2 / F-02: these hold.** The hit path (:6-8) and the await-then-write gap (:9, :12) support both, including that a bare `pop` does not close the race; no challenge to mechanism or P0.

2. **C3 (affects F-04, F-05, F-11): "removes K2" is conditional, and the preconditions listed under C3 are too narrow.** They require only that `fetch_user_by_token` reject *revoked* tokens, but removing :12 fixes token expiry only if the query also rejects expired ones, and fixes account disable or role change (F-05, K1) only if it returns current user state; K5 names expiry, so the F-11 gate should carry all three: revoked, expired, current principal, each on a consistent read.

3. **C3 invariant: Curlytron's wording is better than mine and should be the acceptance criterion.** "An authentication that *starts* after `revoke` returns does not succeed" is what removal can deliver; a call whose `db` read (:9) preceded the revocation can still return the user afterwards even with no cache, so C3 removes F-02's persistent re-caching, not that single in-flight result. My I1 ("no later `authenticate(token)` returns a user") should be read in this narrower sense.

4. **C3 fallback (F-02): "pop plus a per-process revocation marker checked after :14 (:9 here)" is underspecified.** If the marker is set after `await db.revoke_token` (:16), a commit followed by an exception or cancellation skips it; it must be set before the await, checked both on hits and before the write at :12, and have a defined outcome when the revoke fails and a retention rule no shorter than any entry or in-flight fetch it guards.

Principle check on point 4 (changed consequence only): the marker adds a second piece of revocation state with its own ordering and retention rules, owned by the cache rather than the revocation authority, and still does nothing for F-03. This strengthens the preference for removal; it is not a ground to reject a cache if an owner states a revocation-delay requirement and load evidence.

## Registry check on my findings
F-01, F-02, F-04 to F-09 and F-11 keep the meaning of L-1, L-2, L-4 to L-9 and the L-1 residual. Two recorded differences:
- **F-02:** "Medium (frequency)" is not my rating; I left timing likelihood unknown. Keeping it as another worker's estimate is fine if labelled as unmeasured.
- **F-03:** basis is now Assumed; I recorded Inferred. I suggest splitting the basis rather than the finding: per-process scope of `CACHE` (:3) is **Observed**; existence of other processes or revocation paths is **Assumed**. Priority P1 unchanged.

## New findings and priorities
No new material finding. No priority changes suggested.


---
## 1B reply: curlytron

# Curlytron: Phase 1B (informed cross-critique)

Source-only; nothing executed. Lines: app/auth_cache.py, line 1 = `import time`. My 1A numbers were offset by +5 (:20-21 is :15-16, :17 is :12), as the orchestrator noted.

## Critique of Moebot

1. **F-01, F-02, F-10 (M-8 and the cached fallback): a simpler bounded design was missed.** If an owner accepts a revocation delay T, stamping `expires` from a time taken *before* `:9`, with TTL ≤ T and a monotonic clock, already bounds the F-02 late write, because the read follows the stamp and a revoke that the read missed follows the read (`:9`, `:12`). Moebot's requirement (b), a no-late-write guard, is then unnecessary new state; it is needed only for immediate revocation.
2. **F-01/F-02, proposed checks 1-3:** they demand `None` immediately, which holds for deletion or an immediate-revocation requirement but would fail an accepted bounded-delay design. Make the expected result depend on the delay decision (`None` at once, or no later than T after the revoke commits).
3. **F-01, containment ("up to 1 hour, restart all instances"):** the restart is sound if every old process has stopped after the revoke commits (a rolling restart leaves a window until then, and it relies on F-11). "Up to 1 hour" is not a strict bound where no restart happens, since expiry is stamped after the fetch and uses wall-clock time (`:12`; F-09, F-10).
4. **F-05 (M-5), "cache identity only and read permissions fresh":** a cached token-to-identity hit at `:6-8` still skips the validity check, so a revoked token keeps authenticating and F-01 stands. This alternative is safe only if token validity is also read fresh.
5. **F-12 (M-9):** the observation holds, but a database lookup for an unknown token is ordinary authentication and neither cache choice changes it. Suggest recording it as a load note with disposition Deferred, not as a defect of this module.
6. **F-01, F-02 (including the commit-then-raise case), F-03, F-04, F-06 to F-08, and deletion as the preferred fix:** these hold. F-04 expiry capping would also need `fetch_user_by_token` to expose the token expiry, which the source does not show (`:9`).

## New material item

| Alias | Entry | Basis / confidence | Priority |
|---|---|---|---|
| N1 | Bounded-delay remediation for F-01, F-02, F-03, F-05 and F-10: take `started = monotonic()` before `:9` and write `expires = started + T` at `:12`; never refresh on a hit. No eviction, generation or cross-process channel is needed for the bound. Preconditions: an owner-accepted T > 0, and a read that reflects completed revocations (no lagging replica). It does not cover F-04 (token expiry), F-06 or F-08. | Inferred from the `:9`/`:12` ordering / High under the preconditions | Remediation alternative, not a new defect |

**Principle check (changed consequences only):** First principles: this contains staleness and does not eliminate it, so it is unfit for an immediate-revocation requirement. SRP: `db` remains the authority and the cache is an explicitly time-limited copy. DRY: the validity decision is still duplicated, with a declared bound in place of coordination. **Deletion remains my recommendation**; N1 is the fallback if measured load requires a cache and T is accepted. This also narrows my 1A C3 text: for bounded delay, the per-process revocation marker I suggested is unnecessary.

## Registry check on my findings

Meaning is kept for F-01 (C1), F-02 (C2), F-04 (K2), F-05 and F-03 (K1) and F-09 (K6). Changes to report:
- **F-03:** my K1 basis was Inferred for the code, with the outside paths Assumed; the registry says Assumed. I accept this.
- **F-07 (K3):** dropped my limit that `None` results are not cached, so junk tokens do not grow the map. Please keep it, as it bounds reachability.
- **F-08 (K4):** dropped "retained even after revocation or expiry". Please keep it.
- **F-11 (K5):** dropped the consequence that if the query does not exclude revoked tokens, `revoke` has no effect even on a cold cache. Please keep it, since deletion alone would not fix that.
- **C3** (delete the cache) is a remediation and has no row. Please carry it to adjudication with its preconditions: the query rejects revoked tokens, the read is not stale, and the database can take one lookup per request.

No priority changes suggested except the F-12 disposition above.


---
## 1B reply: moebot

# Moebot: Iteration 1B (informed cross-critique)

Source-only; nothing executed. Lines: app/auth_cache.py, line 1 = `import time`.

## Critique of Larrynator

1. **I1 wording (F-01, F-02, F-11). Challenge.** "No later `authenticate(token)` returns a user" is not met even with the cache deleted: a call that read the DB at :9 before the revoke committed can still return that user after `revoke` returns. The testable invariant is "no authentication that *starts* after `revoke` returns succeeds"; bounding in-flight requests is a separate requirement decision.

2. **L-2 fallback remedy (F-02). Challenge, narrows the remedy and not the finding.** A "revocation generation checked before the write at :12" is still unsafe if it is bumped only before `await db.revoke_token` (:16): a miss that starts after the bump but reads before the commit sees an unchanged generation and caches the token. It needs a marker that stays set from before the DB call onward, including on raise or cancel, or a bump both before and after in a `finally`.

3. **L-2 "checked on hits, owned by the same authority that revokes" (F-02, F-03). Challenge.** If that authority is the DB, every hit needs a DB round trip and the cache has little reason to exist; if it is process-local, F-03 stays open. The fallback should say which, and by default this is an argument for deletion.

4. **Cheapest checks (F-02, F-03). Gap.** Checks 1-3 would pass an incomplete cache-keeping patch: none covers `revoke_token` committing and then raising, which L-2's own text names, and none revokes through a second instance or out of band (check 4 only asks whether such paths exist). Add both as cases if any cache survives.

5. **Holds:** L-1 (:6-8, :15-16), the L-2 mechanism (:9, :12), L-3, the removal recommendation, and its stated dependency on a consistent, non-lagging read (F-11). No challenge to L-4 through L-9.

## Registry check (my findings)

Meaning is kept for M-1 to M-7 and M-9 (F-01 to F-08, F-12). Two notes:
- **F-09:** I labelled the wall-clock *choice* Observed and only a significant clock step Assumed; the registry has a single "Inferred". Please record the split. F-10 is fine.
- **Containment action:** my interim step (treat revocation as taking up to 1 hour; restart all instances after a security-driven revoke) is an action, not a finding, so the registry does not carry it. Keep it in the action list for an already-deployed case. It is only a mitigation: it depends on the restart reaching every instance and on the DB read being current (F-11).

## New material

None as a defect of this module. Point 1 above is a gate-wording item (alias **M-N1**; Inferred from :9-13; priority P2): state whether requests in flight at revocation time may still succeed.

**Priority suggestion, F-12:** keep it at P2 at most and label it an out-of-scope hardening note, not a cache defect. Looking up unknown tokens in the DB (:9-11) is correct behavior, and deleting the cache does not change it.

## Remediation direction

I still support deletion. Its materially changed consequences:
- **First principles:** it removes the stored stale answer behind F-01 to F-03 and F-05 rather than bounding it. It does nothing about a stale source: a lagging replica or a cache inside `db` would reproduce F-01, so F-11 is a release gate and not a footnote.
- **SRP:** token validity has one owner, the DB. No invalidation duty is left for `revoke` to forget.
- **DRY:** one validity rule instead of :7 plus the DB query.
- **Cost that changes:** every valid request now reads the DB, so auth latency and availability follow the DB's. Failing closed during a DB outage is the right direction for revocation (today warm tokens keep working, revoked or not), but it is a visible behavior change. Capacity is unknown, so gate rollout on an agreed DB load and latency ceiling. An unmet ceiling reopens the design question; it should not quietly restore the 3600 s cache.
