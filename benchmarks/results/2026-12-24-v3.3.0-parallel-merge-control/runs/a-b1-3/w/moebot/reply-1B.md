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
