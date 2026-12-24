# Authorization cache review: `app/auth_cache.py`

# Part 1: Decision brief

## Recommendation

**Do not release this code as it stands.** Remove the token cache so that every authentication asks the database. Release the change only after you have shown that the real database layer rejects a revoked token as soon as revocation has returned.

This assumes that "revoke" means the token stops working. No delay allowance or caching requirement was supplied.

## Why

1. **Revoked tokens keep working.** `revoke` updates only the database. A token already in the cache is accepted without asking the database, for up to 3600 seconds after it was cached. Whoever holds a leaked or logged-out token keeps that user's access, while revocation appears to have succeeded. This is read directly from the control flow (lines 6-8, 12, 15-16).
2. **Clearing the cache inside `revoke` would not fix it.** A lookup already waiting on the database can return after revocation and write the token back into the cache for another hour. If the clear happens only after the database call, it is also skipped when that call saves the revocation and then fails or is cancelled. Both follow from the code but were not reproduced; how often the first happens depends on database behavior that is unknown.
3. **The cache belongs to one process.** With several workers or hosts, or revocation done by an admin tool or direct database edit, other copies never hear of it. Your deployment is unknown.
4. **The same cache can hide other changes.** A token expiring sooner than an hour, a disabled account or a reduced role may not take effect until the entry expires. This depends on what the database and the user record hold.

Removing the cache closes all of these cache paths without adding locks or invalidation messages. The cost is a database read on every authentication, and authentication failing or stalling when the database does. Neither load nor capacity is known.

## What to do

All of this is proposed. Nothing has been changed or run.

1. **Start here: settle what "revoked" must mean.** A named owner answers in writing: (a) how long after `revoke` returns a token may still work (suggested: zero for new lookups); (b) whether a lookup already in progress may succeed once; (c) every way tokens get revoked and how many processes serve authentication; (d) whether tokens expire and what enforces it; (e) how quickly account disabling and role reduction must apply. *Blocks release.*
2. **Remove the cache.** Search first for callers or tests that pass `now` or use `CACHE`. The result is:

   ```python
   async def authenticate(token, db):
       return await db.fetch_user_by_token(token)

   async def revoke(token, db):
       await db.revoke_token(token)
   ```

   Do not add a fallback that serves old results when the lookup fails. If `revoke` raises or is cancelled, treat the outcome as unknown and retry, after confirming that repeating a revocation is safe. Also check callers and gateways for another cache of token results. *Blocks release.*
3. **Test the change.** With a controllable fake database, check that revoked tokens are rejected, including revocation during a lookup and revocation that saves and then fails, and that valid tokens still work. *Blocks release.*
4. **Test the real database layer.** This is the check that shows whether revocation really works: a fake cannot. Cover revoked and expired tokens, read replicas and any database or gateway cache, a second process, each other revocation route, disabled accounts and reduced roles. If it fails, fix the database lookup or read route. *Blocks release.*
5. **Check load and outage behavior.** Replay twice the observed peak authentication rate for 30 minutes (a placeholder figure; the peak is unmeasured), then make the database unavailable and then very slow. No request in those failure cases may return a user. The owner sets latency, error and timeout limits beforehand. *Blocks rollout.*
6. **Replace every old instance.** Old processes keep their own cache, so a mixed fleet or a rollback still accepts revoked tokens. Do not call the problem fixed until all instances run the tested version. *Blocks closing the issue.*

One lower-priority item can wait: asking whether something in front of this function limits floods of unknown tokens. The other smaller cache problems (unlimited growth, raw tokens held in memory, clock changes, shared user objects, one cache across several databases) go away with step 2.

If a revoked token must be cut off before the fix ships, restarting every process is the only cache flush visible in this code. It does not help if the database layer itself still accepts the token.

## What would change this

- **A measured need for caching.** If the database cannot carry the load even with more capacity, a cache could return, but only with a maximum revocation delay chosen by an owner, a named person responsible and a condition for removing it. A short expiry limits the exposure and does not remove it.
- **The database layer accepts revoked tokens, or reads lag.** Removing the cache would then not be enough; that layer must be fixed first.
- **In-progress requests must also fail after revocation.** Removing the cache would then not be enough, and a further design decision is needed.
- **The business accepts a revocation delay.** That would reopen whether a short-lived cache is acceptable.

## How far to trust it

The 16-line snippet was read, not run. The database code, callers, token creation and storage, gateways and deployment were not examined, so the flaw in the code is solid but its real-world exposure is unknown. This was a focused review, not an exhaustive one. Three separate reviewer contexts were used, probably from the same model family, so their agreement is not independent proof. None disagreed with removing the cache.

*Supporting detail, test definitions and every finding are in the review record below.*

---

# Part 2: Review record

## 1. Verdict and scope

**Verdict:** hold release; adopt R-1 (remove the positive cache), Proposed, gated on D-1 and G-A to G-E.

| Item | Value |
| --- | --- |
| Execution mode | Mode A, isolated workers, relayed by files |
| Active personas | Larrynator, Curlytron, Moebot; none missing |
| Not active | Shempomatic: focused bug review, no zero-based design question |
| Model-family mix | Not observable to the orchestrator; assume shared family |
| Artifact | `app/auth_cache.py`, 16-line snippet in task.md; no commit or version supplied |
| Anchoring / breadth / stage | Artifact; focused security; adoption/release (assumed) |
| Phases | 1A, 1B, adjudication and lock, 3, synthesis. 1C not applicable; 2 skipped |
| Evidence achieved | Source-Checked. Nothing executed or applied; all fixes and checks Proposed |

**Assumed invariant:** once `revoke(T)` completes, no later `authenticate(T)` returns a user. The snippet does not state it.

**Coverage limits:** `db` implementation, callers, transport, token generation and storage, gateways, deployment and runtime behavior were not inspected.

## 2. Prioritized action plan

L = Larrynator, C = Curlytron, M = Moebot. Basis is Observed, Inferred or Assumed; every finding's support is Source-Checked. Each 1A finding was critiqued by only one other persona.

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-01 / P0 / 1A | Cached token survives revocation | R-1; full cut-over | Observed; G-B, G-E | High; L, C, M agree |
| F-02 / P1 / 1A | In-flight lookup re-caches revoked token | R-1 | Inferred; G-B M3-M5 | High permitted, occurrence unknown; no priority dissent |
| F-03 / P1 / 1A | Other processes and revocation paths miss cache | R-1; enumerate paths | Inferred; G-C P cells | High mechanism; no dissent |
| F-04 / P1 / 1A | Fixed TTL outlives shorter token expiry | R-1; `db` enforces expiry | Inferred; G-C expired | Medium; no dissent |
| F-05 / P1 / 1A | Stale user hides disable or role reduction | R-1; `db` contract | Inferred; G-C U1, U2 | Medium; no dissent |
| F-09 / P1 / 1A | Lookup may not reject revoked tokens | Confirm contract; fix in `db` | Assumed; G-C | Low that defective; unresolved |
| F-14 / P1 / 1B | Post-revoke lookup may read stale state | Fix read route | Assumed; G-C | Low that defective; C not asked |
| F-06 / P2 / 1A | Unbounded cache, stale entries never evicted | R-1 | Observed; G-A | High; no dissent |
| F-07 / P2 / 1A | Raw bearer tokens kept as keys | R-1 | Retention Observed, exposure Inferred; G-A | Medium; no dissent |
| F-08 / P2 / 1A | Backward clock step extends acceptance | R-1 | Inferred; G-A | Medium-High; L gave High |
| F-10 / P2 / 1A | Token-only key crosses `db` instances | R-1 | Inferred; G-A | Medium; conditional on multiple authorities |
| F-11 / P2 / 1A | Shared mutable user object across callers | R-1 | Inferred; G-A, cache only | Low-Medium; C: conditional |
| F-12 / P2 / 1A | Expiry stamped after the database read | R-1 | Inferred; G-A | Medium; no dissent |
| F-13 / P2 / 1A | No throttling of unknown tokens here | Ask upstream owner; add no cache | Inferred; no gate | Medium; C: upstream question only |
| F-15 / P2 / 1B | R-1 shifts all load and outages to `db` | Load test; fail closed | Inferred; G-D | High load shifts, impact unknown |
| F-16 / P2 / 3 | R-1 signature change may break users | Search callers first | Inferred; G-A | High if users exist; L only |

## 3. Decision gates and first strike

**First strike:** read `fetch_user_by_token` and `revoke_token`, then run G-C's revoked cells on the primary and replica routes. This decides whether R-1 actually revokes (F-09, F-14). D-1 should be requested at the same time because it fixes the expected outcomes.

All gates below block adoption/release, are Proposed and have not been run. Trial counts, lag and load figures are Assumed/Provisional. Gates come from the Phase 3 validation reply; the caller search in G-A was added by the orchestrator without persona review.

### D-1 Requirement decisions
- **Affects / claim:** meaning of "revoked" (F-01 to F-05, F-14).
- **Method:** a named owner answers: (a) maximum delay after `revoke` returns (proposed 0 for lookups started afterwards); (b) whether an in-flight lookup may return the user once; (c) every revocation path and the worker topology; (d) whether tokens expire and who enforces it; (e) required effect and delay for account disable and role reduction.
- **Accept:** all five answered in writing. **Evidence:** open. **Value:** fixes the oracles. **Failure:** release held.

### G-A Cache removal (static)
- **Affects / claim:** R-1 removes the cache paths of F-01 to F-08 and F-10 to F-12.
- **Method:** inspect the final artifact and its `db` wrapper for any stored lookup result; search callers and tests for `now` and `CACHE` (F-16), and callers and gateways for another token-result cache.
- **Accept:** no `CACHE` or equivalent; every `authenticate` call awaits `fetch_user_by_token`; lookup errors return no user; no caller or test left broken.
- **Evidence:** not run (current source fails at `:6-8`, `:12`). **Value:** cheapest check. **Failure:** release held.

### G-B Behavior with a controllable fake `db`
- **Affects / claim:** F-01, F-02. Seven cells, 30 trials each, ordering forced with await barriers.

| Cell | Sequence | Expected |
| --- | --- | --- |
| M1 | Authenticate valid T (success control) | T's user |
| M2 | Authenticate, revoke, authenticate | None |
| M3 | Hold lookup after it read "valid"; revoke completes; release; authenticate again | New call None; held call per D-1(b) |
| M4 | Authenticate; revoke commits then raises; authenticate | Revoke raises; then None |
| M5 | Authenticate; revoke commits then is cancelled; authenticate | Cancellation propagates; then None |
| M6 | Revoke T, authenticate valid U (success control) | U's user |
| M7 | Lookup raises | Error or None; never a user |

- **Harness control:** first run M2, M3 and M4 on the current source. Each must fail there, or the harness is not observing the defect.
- **Accept:** all 30 trials in all 7 cells meet the expectation. **Evidence:** not run. **Value:** catches partial fixes such as `CACHE.pop`. **Failure:** release held.
- **Recurrence guard (same harness):** with a counting fake, two calls must cause two lookups; after the fake's answer changes to None, the next call must return None.

### G-C Real `db` layer contract
- **Affects / claim:** F-03, F-04, F-05, F-09, F-14. A fake cannot prove these.
- **Core cells:** state {valid, revoked, expired} x read route {primary, replica, DB-layer or gateway cache} = 9 cells. A route may be marked absent only with configuration evidence. 30 trials per present cell, each lookup started after the state change returns; replica and cache cells run with 5 s injected lag.
- **Added cells, 30 trials each:** P1, revoke in process A and authenticate in process B; P2.n, one cell for each revocation path listed in D-1(c) other than `revoke`; U1, account disabled; U2, role reduced.
- **Accept:** valid gives the user; revoked, expired and disabled give None; P cells give None; U2 returns the reduced role; all within the delays set in D-1.
- **Evidence:** not run. **Value:** decides whether R-1 revokes. **Failure:** release held; fix the `db` layer or read route, with no compensating cache or filter in `authenticate`.

### G-D Load and outage
- **Affects / claim:** F-15, R-1 adoption.
- **Method:** replay authentication load at 2x observed peak for 30 minutes, then O1 (`db` unavailable) and O2 (lookup hanging past the deadline), 30 requests each. `:9` shows no timeout, so name who owns it.
- **Accept:** latency and error ceilings set beforehand by the owner (open); 0 of 30 requests in each fault cell returns a user; each O2 request ends by the owner's deadline (open).
- **Evidence:** not run; peak unmeasured. **Value:** shows whether removal is operable. **Failure:** rollout held; add `db` capacity, not a stale fallback.

### G-E Fleet cut-over
- **Affects / claim:** closure of F-01 in deployment.
- **Method:** list running instances with artifact version; repeat P1 against production-equivalent routing; exclude rollback to the cached version.
- **Accept:** 100% of instances serving authentication run the gated version. **Evidence:** not run; topology unknown. **Failure:** F-01 stays open.

### Gate coverage and later hardening
- F-03 is covered only for paths listed in D-1(c); an unlisted path is untested.
- F-04 and F-05 are untested until D-1(d) and (e) are answered; the release stays held meanwhile.
- F-11: object reuse inside `db` is untested; G-A covers only sharing through `CACHE`.
- **Later hardening (non-blocking):** F-13.
- If R-2 replaces R-1, G-A does not apply, and F-02 to F-08 and F-10 to F-12 need new cells (including clock step, expiry stamping, bounds, mutation, multiple `db`). This plan does not cover R-2.

## 4. Evidence, mechanisms and adjudications

**Anchors re-read by the orchestrator:** `:3`, `:5`, `:6-8`, `:9`, `:10-11`, `:12`, `:13`, `:15-16`. All decisive anchors were confirmed.

**Decisive mechanisms**
- **F-01:** `revoke` (`:15-16`) writes only to `db`. A live entry returns at `:6-8` without consulting it. `:12` sets the 3600 s lifetime.
- **F-02:** a lookup begun while T was absent or expired suspends at `:9`; revocation commits, and any added eviction runs; the lookup resumes and writes T at `:12`. Eviction before the await allows a refill. Eviction only after it is skipped if `revoke_token` commits and then raises or is cancelled.
- **F-03:** the process-local dict (`:3`) is Observed; multi-process deployment and outside revocation paths are Inferred or Assumed. A restart of every worker is the only flush visible in this code.
- **F-06:** entries are replaced only by a later successful lookup; a None result (`:10-11`) leaves the stale entry. Invalid tokens are not cached, so random tokens do not grow it.

**R-1 assessment (Proposed; supported by L, C, M)**
- First Principles: the requirement is that a revoked token stops authenticating. No supplied requirement needs a cache. R-1 eliminates the cache-induced failure class.
- SRP: `db`, which writes revocations, owns token validity.
- DRY: `CACHE` is a second unsynchronized copy of validity knowledge. No trust-boundary redundancy is lost.
- Boundaries: if `revoke(T)` returns normally, lookups started afterwards must return None. This rests wholly on `db` and assumes revoked tokens are never reinstated. A lookup begun earlier may still return the user, with no time bound, and callers may retain it. If `revoke` raises or is cancelled, the state is unknown and the caller retries, assuming idempotence.

**R-2 assessment (cache with a bounded delay or per-hit version check): fallback only**
- First Principles: a TTL tolerates staleness. A version check eliminates it only with consistent reads from the same authority.
- SRP: it splits ownership of validity between `db` and the cache.
- DRY: it keeps a second copy of the rule and adds invalidation or version coordination.
- Ruling (Revised): allowed only with a measured need, an owner-defined maximum delay, an accountable owner and a removal condition, recording R-1 as the deferred structural alternative. No persona dissent.

| Challenge | Ruling | Effect |
| --- | --- | --- |
| Evicting before the DB call is "worse" | Accepted in part | True only relative to evicting after, not to current code; F-02 unchanged |
| In-flight requests widen the window | Accepted | Only cache misses race; reachability narrowed; F-02 mechanism stands |
| Removing the cache alone closes revocation | Accepted | Post-revoke visibility became a release gate; F-14 registered |
| Per-hit version check as a remedy | Accepted | Needs atomic updates on every path; drop unless required and measured cheaper |
| Key the cache by `db` object | Accepted | Rejected as a fix: `db` may be a per-request handle |
| Add negative caching | Accepted | No negative cache; F-13 stays an upstream question |
| Fake-`db` tests prove revocation | Accepted | Real-layer gate G-C added |
| Cap TTL at token expiry | Accepted | Needs an interface change to return expiry |
| Generation counter fixes the race in one process | Accepted | Not a fix without a commit-then-fail contract and test |
| TTL measured from the DB read | Accepted | Only a pre-call timestamp is observable; bound must include DB staleness |
| R-1 costs only one read | Accepted | Load and outage gate; no stale-on-error fallback; F-15 registered |

**Materiality lock:** No Material Friction. Zero issues locked; the open items are evidence gaps for the gates. Phase 3 ran because the P0 (F-01) is unfixed. No later challenge required another round.

**Changes to the recommendation:** revocation visibility in the real `db` layer became a release condition (1B); load/outage behavior was added (1B); mixed-fleet and rollback exclusion and the caller search were added (3).

## 5. Finding dispositions and coverage

| ID | Worker aliases | Adjudication | Disposition |
| --- | --- | --- | --- |
| F-01 | L-1, C-1, M-1 | Accepted | Action planned |
| F-02 | L-2, C-2, M-2 | Accepted | Action planned |
| F-03 | L-3, C-5, M-3 | Accepted | Action planned |
| F-04 | L-4, M-4, part C-6 | Accepted | Action planned |
| F-05 | L-5, M-5, part C-6 | Accepted | Action planned |
| F-06 | L-6, M-6, part C-8 | Accepted | Action planned |
| F-07 | L-7, M-8, part C-8 | Accepted | Action planned |
| F-08 | L-8, M-9, part C-9 | Accepted | Action planned |
| F-09 | C-4 | Accepted | Unresolved (G-C) |
| F-10 | C-7 | Accepted | Action planned |
| F-11 | M-10 | Accepted | Action planned |
| F-12 | part C-9 | Accepted | Action planned |
| F-13 | M-7 | Accepted | Deferred |
| F-14 | L-X3, M-X3 | Accepted | Unresolved (G-C) |
| F-15 | M-11 | Accepted | Unresolved (G-D) |
| F-16 | L-9 | Accepted | Action planned |

"Accepted" means the claim or evidence gap stands as registered. It does not mean a defect was reproduced or a fix verified. C-3 was a remedy proposal and is carried as R-1.

**Coverage:** focused review of the snippet; no comprehensive ledger. No repository search or runtime check was performed.

## 6. Unresolved disagreements and remaining blind spots

- No material disagreement remains on the verdict or priorities.
- Unknown: `db` revocation, expiry and consistency behavior; deployment topology; other revocation paths; what `user` carries; callers and gateway caches; load and capacity; idempotence of `revoke_token`.
- Contributions likely share a model family, so agreement is not independent corroboration.
