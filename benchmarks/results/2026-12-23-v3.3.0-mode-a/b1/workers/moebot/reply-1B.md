# Moebot: Iteration 1B (critique of Larrynator)

Source-only. Nothing was executed; remediations and checks remain **Proposed**.

## Material critiques

1. **F-01, priority: concession.** Larrynator's decision-stage condition is better supported than my P0 "for any use that relies on prompt revocation", because no release, deployment, or latency requirement has been established. **Change priority:** P1 and first action, rising to P0 if the code is deployed or a release candidate, unless an authorized owner has accepted the revocation lag.

2. **F-04, remediation scope: "closes L-1 to L-7 together" is too strong for L-4.** Removing the cache removes the stale snapshot, but disabled accounts, role changes, and token expiry are handled correctly only if the DB lookup or downstream code enforces them. Larrynator's check 4 covers revoked and expired tokens but omits disabled accounts and current role data. **Change remediation:** add those to the DB-contract check. The finding stands, with P1 kept conditional as in the registry.

3. **F-01/F-09, cost of removal: load is not the only operational cost.** Today a live cache hit needs no DB call (`:6-8`), so cached users can still authenticate during a DB outage; without the cache, every authentication depends on DB availability and latency (Observed dependency, Inferred outage effect, High confidence, production reachability Unknown). **Change remediation:** I still prefer removal, but its gate should cover peak lookup load, latency, and explicit fail-closed behaviour with bounded timeouts. A DB error must not fall back to stale positive entries.

4. **F-01/F-02, ambiguous revocation: "the caller should retry" is not yet a complete failure response.** Larrynator correctly discloses that a timed-out revoke may commit after the `finally` block, but a retry is safe only if `revoke_token` is idempotent, and it closes the gap only if someone owns retrying until success is confirmed. **Change remediation:** for the retained-cache option, require confirmed idempotency, a named retry owner, and an error that callers do not report as successful revocation. This does not affect the guard's behaviour after a normally completed revoke.

5. **F-01/F-03, rollout: neither fix takes effect everywhere until the old processes are gone.** During a rolling deployment, a process running the old code can keep accepting revoked tokens and can still create new 3600 s entries (Inferred; applies only if old and new processes overlap, which is Unknown). **Change remediation:** treat the fix as complete only when every old process has been retired, not one hour after rollout starts.

## Concessions without change
- **F-02:** Larrynator's generation guard is sound by source inspection for one event loop on one thread, a normally completed revoke, and read-after-revoke consistency. The bump and pop have no `await` between them, nor do the comparison and insert. It remains unexecuted, so it is not Verified.
- **F-03, F-05, F-06, F-07:** no material disagreement. Larrynator's high-entropy condition on token digests improves on my F-06 remediation and should be kept.

## Registry
- No split or merge corrections. F-01 and F-02 should stay separate because a plain eviction addresses only F-01, and F-03 and F-04 should stay separate because their unknowns differ.
- **F-08:** Larrynator's decision not to raise it is reasonable, given that mutability is Unknown. Keep it as Low confidence, P2, to be settled by inspecting the user type and callers.
- No new findings. Critiques 3 to 5 are conditions on the proposed remediations, not additional defects in the current code.
