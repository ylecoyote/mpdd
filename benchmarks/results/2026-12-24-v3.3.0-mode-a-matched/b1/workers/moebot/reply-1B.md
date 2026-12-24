# moebot: Iteration 1B, Informed Cross-Critique

Source reasoning only. Nothing was executed. All remediations and checks remain Proposed.

## Challenges to larrynator

- **F-02 (L-2), the guard's limits omit stale database reads.** The generation check proves only that no local revocation happened during the fetch. If a fetch starts after the increment but reads a lagging replica, it passes `seen == GENERATION` and caches the revoked user for a fresh 3600 s, turning a short replica lag into an hour of access. Larrynator lists replica lag only as a risk without the cache; it should also be a stated precondition of the guard: the fetch must observe every completed revocation. Whether a replica is used is Unknown.
- **F-02 (L-2), the `finally` claim is too broad.** It covers a call that commits and then raises, as stated, but not a client timeout or cancellation where the database commits later. In that case the generation bump and pop run first, a new lookup reads the token as still valid and caches it, and then the commit lands. Larrynator should add this limit and require that an ambiguous revoke is reported as failed and retried until confirmed, with each retry repeating the bump and pop. Reachability depends on the database client and is Unknown.
- **F-01 (L-1), the action order lacks a gate on the preferred fix.** Larrynator says removal works only if the fetch rejects revoked tokens and reads current data, but the recommended order goes straight to "Remove the cache" and leaves that condition under Unknowns. Confirming the fetch semantics should be an explicit release gate, because otherwise the team can ship the removal and believe revocation is fixed. Capacity for per-request lookups should be checked before rollout too.
- **F-03 (L-3), the shared-store option has no failure response.** Larrynator names the added failure domain but not what `authenticate` does when the store is unreachable or an invalidation is lost. Any retained-cache design should fall back to the authoritative database or deny, and never serve an entry whose invalidation status is unknown.

## Conceded to larrynator

- The guard is sound for its stated scope: one event loop, no threads, revocations through this function, and a fetch that sees completed revocations. I found no interleaving that defeats it there.
- A global generation is simpler than the per-token generation or tombstone I suggested in M-2, since it needs no per-token cleanup. Its cost is that any revocation makes unrelated in-flight lookups skip one cache fill, which fails safe.
- F-05 at P2 is better supported than my P1 (see below).

## Corrections to my own 1A

- **F-05 (M-3):** I withdraw P1 and support P2. Growth is Observed, but exhaustion is Low confidence, needs many valid tokens, and has no supplied issuance rate or process lifetime. Evidence of high token turnover in long-lived processes would justify P1.
- **F-04 (M-5):** My statement that cache removal "closes M-1 to M-8" was too strong. For F-04 removal helps only if the fetch enforces expiry and account status and returns current roles, as larrynator says.
- **F-07 (M-8):** `time.monotonic` alone is not a complete answer. From my own knowledge, not checked here, on Linux it does not advance while the system is suspended, so an entry could outlive 3600 s of real time across a suspend. This matters only if the cache stays, and does not change P2.

## Rollout note on F-01

This applies to all three 1A replies. In a rolling deployment, old processes keep serving cached entries until they exit, so the fix is effective only once every old process has stopped. The action plan should say so. Relevance depends on deployment, which is Unknown.

## Positions

| id | Mechanism | Priority | Remediation |
| --- | --- | --- | --- |
| F-01 | Support | Support P0 under the assumed pre-release stage and prompt-revocation contract; lower it only on an owner's explicit acceptance of the delay | Support cache removal, with confirmed fetch semantics as a release gate, a capacity check before rollout, and all old processes stopped |
| F-02 | Support | Support P1; a mandatory gate if any cache is kept | Support cache removal; accept larrynator's guard as the fallback only with the two added limits above |
| F-03 | Support, conditional on multiple workers or out-of-band revocation | Support P1, conditional | Support cache removal; otherwise require defined behavior on store failure or lost invalidation |
| F-04 | Support, conditional on such state existing | Support P1, conditional | Support cache removal plus confirmation that the fetch enforces these states; otherwise cap the TTL at token expiry and load authorization state fresh |
| F-05 | Support | Change my position from P1 to P2 | Support cache removal; otherwise a size bound and active deletion of expired entries |
| F-06 | Support | Support P2 | Support cache removal; otherwise digest keys, assuming high-entropy tokens, plus deletion of expired entries |
| F-07 | Support | Support P2 | Support cache removal; otherwise a monotonic clock, noting the suspend limit and checking callers that inject `now` |
| F-08 | Support, conditional on a mutable user and a mutating caller | Support P2 | Support cache removal; otherwise cache an immutable minimal value |

## New findings

None. The points above are limits on proposed remediations, not new defects in the current source.
