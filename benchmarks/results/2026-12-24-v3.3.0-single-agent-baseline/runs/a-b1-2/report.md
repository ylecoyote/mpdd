# MPDD security review: `app/auth_cache.py`

## 1. Executive verdict and scope

**Do not adopt this code as written.** `revoke` does not clear the cache, so a revoked token that was already cached keeps authenticating in that process for up to 3600 s. Remove the cache, after confirming that the database lookup rejects revoked tokens.

- **Mode:** A, isolated relayed workers. Roster: Larrynator, Curlytron, Moebot. No Shempomatic. None missing.
- **Model mix:** worker models were not disclosed to the orchestrator. Treat them as one shared family; their agreement is not independent corroboration.
- **Phases run:** 1A, 1B, adjudication, 3, synthesis. 1C not applicable. 2 skipped (No Material Friction).
- **Artifact:** the snippet in `task.md`, the only version. `:N` below means snippet line N of `app/auth_cache.py`.
- **Evidence achieved:** source reading only. Nothing was executed, changed or applied. Every remediation and check is **Proposed**.
- **Breadth:** focused. Callers, the database layer, deployment and revocation authorization were not available.

## 2. Prioritized action plan

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-01 / P0 / 1A | Cached token survives revocation | Delete cache | Observed; Source-Checked; G-2 | High; all three |
| F-02 / P1 / 1A | In-flight fetch re-caches revoked token | Delete cache | Inferred; G-2 cell M2 | High; all three |
| F-03 / P1 / 1A | Other processes or paths not seen | Delete cache | Inferred; topology assumed; G-2 | Medium; all three |
| F-04 / P1 / 1A | Database rejection of revoked tokens unverified | Enforce read contract | Assumed; G-1 | Unknown; gate agreed |
| F-05 / P1 / 1A | Cache ignores token expiry | Delete cache; database enforces | Inferred; G-3 | Medium; expiry existence unknown |
| F-06 / P1 / 1A | Cache hides user changes | Delete cache; database reflects | Inferred; G-4 | Medium; attributes unknown |
| F-13 / P2 / 1B | Removal shifts load and availability to database | Capacity check, fail closed | Inferred; G-5, G-6 | Medium; raised by Moebot |
| F-14 / P2 / 3 | Removing `now` can break callers | Search callers first | Inferred; G-7 | High; others not asked |

F-07 to F-12 are lower-priority cache issues, listed in section 5.

### Actions, in order

1. **Check the database functions (G-1).** This decides whether removal fixes revocation.
2. **Replace the cache with a direct lookup** (Proposed). `revoke` is unchanged:

   ```python
   async def authenticate(token, db):
       return await db.fetch_user_by_token(token)
   ```

   Delete `import time`, `CACHE` and the `now` parameter, after searching callers and tests for both.
3. **Meet the read contract** (proposed owner: data-access). Each call returns a current, fresh user object, or `None` for unknown, revoked or expired tokens, and for disabled users where that state exists. One read evaluates all of these and sees every commit acknowledged before the call began. No lagging replica, earlier snapshot, memoization or identity map.
4. **Fail closed** (proposed owner: auth caller).
   - A lookup error or timeout denies the request and is reported as service unavailability, not as an invalid token. No stale or earlier identity is reused.
   - A `revoke_token` error or cancellation means "revocation unconfirmed". Alert and retry, assuming the operation is idempotent. Never report success.
5. **Roll out fully.** Old processes keep serving their cache during a rolling deploy, so F-01 to F-03 stay open until all have exited. Rollback brings F-01 back: roll forward or add database capacity. Do not restore `CACHE` to relieve load.
6. **Prevent recurrence.** Route token acceptance through `authenticate`, search unseen sibling modules for other token or user caches, and keep a release-blocking contract test on the real database functions and read topology.

**If this code is already running and a token is compromised:** revoke it, then restart every instance. Do not wait out the TTL. This helps only if G-1 holds.

**Guarantee after the fix:** if revocation committed and `revoke` returned successfully before an `authenticate` call started, that call returns `None` or raises. A call already in flight may still return the user.

**If a cache is later proven necessary:** it is not designed here. Popping the entry in `revoke` is insufficient, whether done before the database call (a concurrent call refills it before commit) or after it (an in-flight fetch writes it back, and a raise or cancel skips the pop). It would need shared revocation state checked on every hit, rejection of fills begun before a revocation, and a maximum staleness accepted by a named owner. A shorter TTL alone only bounds exposure.

## 3. Decision gates and first strike

**First strike:** read the real `fetch_user_by_token`, `revoke_token` and their read routing (G-1). It is cheap, and if revoked tokens are not excluded there, deleting the cache will not fix revocation.

All gates block adoption or release. All are unexecuted. Moebot wrote G-1 to G-6. The orchestrator corrected cell M2, extended G-1 and added G-7; no persona reviewed those edits.

| Gate | Decision and claim | Method | Accept when | Status | Value | If it fails |
| --- | --- | --- | --- | --- | --- | --- |
| G-1 (F-04, F-09) | Removal restores current validity | Inspect database functions and routing | Revoked excluded; no stale or shared object | Unverified | Decides the fix | Block; fix database layer |
| G-2 (F-01 to F-03) | Later calls reject revoked tokens | Matrix A | All cells pass | Proposed | Tests the P0 | Block |
| G-3 (F-05) | Expired tokens rejected | Cell E1, after expiry decision | 30 of 30 return `None` | Open | Closes expiry bypass | Block if expiry required |
| G-4 (F-06) | User changes take effect | Cells U1, U2 | 30 of 30 per cell match owner's rule | Open | Closes stale privilege | Block if required |
| G-5 (F-13) | Database carries the load | Matrix B, production-like | Owner-set latency, error, headroom limits | Open | Avoids auth outage | Hold; add capacity |
| G-6 (F-13) | Failures never authenticate | Matrix C, real caller | 30 per cell; zero successes | Proposed | Confirms fail-closed | Block |
| G-7 (F-14, rollout) | Removal deploys cleanly | Search callers; check fleet | No `now` or `CACHE` users; no old processes | Proposed | Avoids breakage, leftover caches | Block or hold closure |

**Matrix A (G-2), 6 cells, 30 trials each (provisional), all 30 must pass.** Use the real database functions and deployed read topology. P1 and P2 are separate processes. Every cell except M2 starts with a successful authentication in P1.

| Cell | Sequence | Expected |
| --- | --- | --- |
| M1 | `revoke` returns in P1; call in P1 | `None` |
| M2 | **Cold cache.** Hold call A after its database read; `revoke` returns; release A; start call B | B returns `None`; A not asserted |
| M3 | `revoke` returns in P2; call in P1 | `None` |
| M4 | Revoke by another supported path (one sub-cell per path); call in P1 | `None` |
| M5 | `revoke_token` commits then raises; call in P1 | `None` |
| M6 | `revoke` cancelled after commit; call in P1 | `None` |

The M4 sub-cells must be listed before the gate can pass. **Control:** before each cell's revocation, a valid token must authenticate. **Prove the test can fail:** run M1 to M6 on the current file first; each should return the revoked user. Also wrap the lookup in a temporary memoizer and confirm the contract test fails.

**E1:** authenticate, let the token pass expiry, call again; expect `None`. Boundary and clock tolerance are open. **U1:** disable the user, then call. **U2:** change the role, then call. The owner must state the expected result for both.

**Matrix B (G-5), 3 cells; rates and durations open.** L1: forecast peak, valid tokens. L2: burst above peak, same token repeated. L3: peak plus invalid-token flood. Each must stay within the owner-set limits; in L3, an upstream rate limit may shed the excess.

**Matrix C (G-6), 3 cells.** D1: lookup raises; deny or error. D2: lookup exceeds the timeout (value open); deny or error within it. D3: request cancelled during lookup; no success result.

**Later hardening (non-blocking):** none beyond the items deferred in section 5.

## 4. Evidence, mechanisms and adjudications

- **F-01:** a hit at `:6-8` returns without consulting `db`; `:12` sets a 3600 s life; `:15-16` calls only `db.revoke_token`. The requirement that revocation takes effect immediately is inferred from the existence of `revoke`. A missing requirement is not tolerance: any staleness bound needs a named owner.
- **F-02:** call A reads a valid user at `:9` and suspends; revocation completes; A resumes and writes the entry at `:12` for a fresh hour. This depends on the database answering with pre-revocation state, so reachability is unknown.
- **F-03:** `CACHE` is per process (`:3`). Revocation by another path is missed even with one process. The other-process case depends on deployment.
- **Remedy selection:** the requirement is that revoked tokens stop working, and no load requirement justifies the copy. Removal makes the database the only authority on validity and deletes the duplicate rule without new coordination. It does not remove staleness inside or below `db`, hence G-1.
- **Coordinated cache rejected for now:** a local revocation counter cannot see other processes or paths. A shared version check adds a remote read and state that every revocation path must write, with no measured need.

| Challenge | Ruling |
| --- | --- |
| Removal covers expiry, user-state and shared-object issues only if the database read is current and fresh | Accepted |
| Invariant must apply to calls starting after `revoke` returns | Accepted; narrowed F-01 and F-02 |
| Missing staleness requirement must not soften F-01 | Accepted |
| Tests with a fake database cannot verify F-04 | Accepted |
| Request coalescing would let new callers join pre-revocation reads | Accepted; do not add it |
| Removal adds database load and availability dependence | Accepted; registered F-13 |
| A monotonic clock alone would make the cache look repaired | Accepted; moot after removal |
| M2 cannot exercise the race with a warm cache | Orchestrator correction; M2 starts cold |

No material dissent remains among the three personas. They were not separately re-polled on the final wording.

## 5. Finding dispositions and coverage

All anchors in the snippet were re-read at adjudication. Source-Checked covers what the source shows, not the database or deployment behavior assumed around it.

| ID | Mechanism | Basis / support | Priority / confidence / reachability | Adjudication | Disposition |
| --- | --- | --- | --- | --- | --- |
| F-01 | `revoke` leaves cached entry | Observed / Source-Checked | P0 / High / same process, from source | Revised | Action planned |
| F-02 | In-flight fetch writes after revocation | Inferred / Source-Checked | P1 / High / Unknown | Revised | Action planned |
| F-03 | Other processes and paths unseen | Inferred; topology Assumed / Source-Checked | P1 / Medium / Unknown | Revised | Action planned |
| F-04 | Database rejection unverified | Assumed / Unreviewed | P1 / Low that defective / Unknown | Accepted as gate | Unresolved (G-1) |
| F-05 | Fixed TTL ignores token expiry | Inferred; expiry Assumed / Source-Checked | P1 / Medium / Unknown | Revised | Unresolved (G-3) |
| F-06 | Cached user hides disable or role change | Inferred; attributes Assumed / Source-Checked | P1 / Medium / Unknown | Revised | Unresolved (G-4) |
| F-07 | Backward wall-clock step extends entries | Inferred / Source-Checked | P2 / Low / Unknown | Accepted | Action planned (removal) |
| F-08 | No eviction or size bound | Observed; memory impact Inferred / Source-Checked | P2 / High mechanism, Medium impact / Unknown | Accepted | Action planned (removal) |
| F-09 | Hits share one mutable user object | Inferred / Source-Checked | P2 / Low / Unknown | Accepted | Action planned (removal, G-1) |
| F-10 | Raw tokens retained as dictionary keys | Retention Observed; exposure Inferred / Source-Checked | P2 / Low / Unknown | Revised | Action planned (removal) |
| F-11 | No miss coalescing or negative caching | Inferred / Source-Checked | P2 / Low / Unknown | Accepted | Deferred: revisit if L3 fails |
| F-12 | Expiry stamped after await extends staleness | Inferred / Source-Checked | P2 / Medium / Unknown | Accepted | Action planned (removal) |
| F-13 | Removal moves load and availability to database | Inferred / Source-Checked | P2 / Medium / Unknown | Accepted | Unresolved (G-5, G-6) |
| F-14 | Removing `now` raises `TypeError` for callers passing it | Inferred / Source-Checked | P2 / High / Unknown | Accepted | Action planned (G-7) |

**Coverage:** inspected the whole snippet. Not inspected: callers, database implementation and schema, who may call `revoke`, token issuance and transport, logging, deployment. No code searches were possible or run.

## 6. Unresolved items and blind spots

- Whether the database excludes revoked and expired tokens (F-04). This is the largest unknown.
- Whether tokens expire, whether users can be disabled or change role, and what behavior is required then.
- Deployment topology, other revocation paths, authentication load and database headroom.
- Authorization of `revoke` and everything outside this file was not reviewed. This review does not show the authentication system is otherwise sound.
