# Moebot 1B: critique of Larrynator

Source-only; nothing executed. L-1, L-2, L-3 hold as mechanisms. I concede L-4 to L-8, and check (b)'s point that the already in-flight call needs its own stated outcome.

## Challenges

- **M-X1 (F-01, F-02; R-2):** "A local pop plus in-process generation counter can address L-1 and L-2 in one process" holds only if the generation advances even when `revoke_token` commits and then raises or is cancelled (`app/auth_cache.py:16`, L-2's own hazard), and if the recheck covers the write at `:12`. That is new per-token or global state that can grow or over-invalidate, so it should not be offered as a fix without that failure contract and test.
- **M-X2 (F-02, F-12; R-2):** A TTL "measured from the DB read" is not observable to this code; the only safe local anchor is a timestamp taken before the call at `:9`. Even that bounds nothing if the lookup reads a lagging replica, so the stated bound must include DB-side staleness.
- **M-X3 (F-01, F-09; R-1):** Removing the cache "eliminates" the cache-induced path, not the Larrynator invariant: a replica, DB-layer or gateway cache can still accept T after `revoke` returns. Larrynator names the assumption; it should be a release gate on R-1, not a footnote.
- **M-X4 (R-1):** The cost is more than "one DB read per request": every authentication, including currently cached users, then fails or stalls when the DB does. This does not defeat R-1, but it needs a load and DB-outage check before rollout, and must not be answered by a stale-on-error fallback that revives F-01.

## Registry meaning check

M-1 to M-10 keep their meaning (F-01 to F-08, F-11, F-13). The account-disable part of M-3 now sits under F-05, which is acceptable. No change to report.

## Positions and dissent

- F-01 P0: agree. F-02 to F-05 P1: agree. F-09 P1: agree, gated on R-1 adoption.
- F-03: the process-local dict at `:3` is Observed; only multi-process deployment and outside revocation paths are Inferred or Assumed.
- Remedy: R-1 preferred, subject to the F-09 gate and M-11. R-2 only with an owner-stated delay bound.

## Remedy Principle Check (R-2; R-1 was assessed in my 1A)

- First principles: a TTL contains staleness and does not eliminate it; a version check eliminates it only if the version is read from the same authority with adequate consistency.
- SRP: validity ownership splits between the DB and the cache.
- DRY: it keeps a second copy of the validity rule, and adds invalidation or version coordination and a shared failure domain.
- Ruling suggestion: reject R-2 absent a measured need. If adopted, record the structural alternative (R-1), why it was deferred, the maximum revocation delay, an accountable owner and the condition for removing the cache.

## New material item

- **M-11 (R-1 consequence):** R-1 moves all authentication traffic onto `fetch_user_by_token`, with unknown DB capacity, latency and outage behavior. Basis: Inferred from `:6-8`, `:9`. Confidence: High that load shifts; impact Unknown. Suggested P2, with a rollout gate (Proposed): measured authentication rate against DB headroom, and fail-closed behavior on lookup error.
